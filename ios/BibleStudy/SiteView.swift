import SafariServices
import SwiftUI
import WebKit

/// Shows the live site full screen, so site updates appear without a new build.
struct SiteView: UIViewControllerRepresentable {
    func makeUIViewController(context: Context) -> SiteViewController { SiteViewController() }
    func updateUIViewController(_ controller: SiteViewController, context: Context) {}
}

final class SiteViewController: UIViewController {
    private static let host = "bible.macdwellings.com"
    private static let home = URL(string: "https://\(host)/index.html")!

    private var webView: WKWebView!
    private let refresh = UIRefreshControl()
    private var failedURL: URL?

    override var preferredStatusBarStyle: UIStatusBarStyle { .lightContent }

    override func viewDidLoad() {
        super.viewDidLoad()
        view.backgroundColor = UIColor(named: "LaunchBackground")

        let config = WKWebViewConfiguration()
        config.allowsInlineMediaPlayback = true
        // Needed, with WKAppBoundDomains in Info.plist, for the site's service
        // worker (offline reading) to run inside an app.
        config.limitsNavigationsToAppBoundDomains = true
        // The site shows its bottom tabs when it believes it is installed.
        config.userContentController.addUserScript(WKUserScript(
            source: "Object.defineProperty(navigator, 'standalone', { get: function () { return true; } });",
            injectionTime: .atDocumentStart,
            forMainFrameOnly: true
        ))

        webView = WKWebView(frame: .zero, configuration: config)
        webView.navigationDelegate = self
        webView.uiDelegate = self
        webView.allowsBackForwardNavigationGestures = true
        webView.isOpaque = false
        webView.backgroundColor = view.backgroundColor
        webView.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(webView)
        NSLayoutConstraint.activate([
            webView.topAnchor.constraint(equalTo: view.safeAreaLayoutGuide.topAnchor),
            webView.bottomAnchor.constraint(equalTo: view.bottomAnchor),
            webView.leadingAnchor.constraint(equalTo: view.leadingAnchor),
            webView.trailingAnchor.constraint(equalTo: view.trailingAnchor)
        ])

        refresh.addTarget(self, action: #selector(reload), for: .valueChanged)
        webView.scrollView.refreshControl = refresh
        webView.load(URLRequest(url: Self.home))
    }

    @objc private func reload() {
        if let url = failedURL ?? webView.url {
            webView.load(URLRequest(url: url))
        } else {
            webView.load(URLRequest(url: Self.home))
        }
    }

    private func openOutside(_ url: URL) {
        if url.scheme == "https" || url.scheme == "http" {
            present(SFSafariViewController(url: url), animated: true)
        } else if ["mailto", "tel", "sms"].contains(url.scheme ?? "") {
            UIApplication.shared.open(url)
        }
    }

    private func showOffline() {
        let alert = UIAlertController(
            title: "Can't reach the site",
            message: "Check your connection and try again. Pages you've already opened may still work offline.",
            preferredStyle: .alert
        )
        alert.addAction(UIAlertAction(title: "Try Again", style: .default) { [weak self] _ in self?.reload() })
        alert.addAction(UIAlertAction(title: "Close", style: .cancel))
        present(alert, animated: true)
    }
}

extension SiteViewController: WKNavigationDelegate {
    func webView(
        _ webView: WKWebView,
        decidePolicyFor action: WKNavigationAction,
        decisionHandler: @escaping @MainActor (WKNavigationActionPolicy) -> Void
    ) {
        // Embedded players (YouTube) load in frames; leave those alone.
        guard let url = action.request.url, action.targetFrame?.isMainFrame != false else {
            return decisionHandler(.allow)
        }
        if url.host == Self.host || url.scheme == "about" || url.scheme == "blob" {
            return decisionHandler(.allow)
        }
        decisionHandler(.cancel)
        openOutside(url)
    }

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        failedURL = nil
        refresh.endRefreshing()
    }

    func webView(_ webView: WKWebView, didFail navigation: WKNavigation!, withError error: Error) {
        refresh.endRefreshing()
    }

    func webView(_ webView: WKWebView, didFailProvisionalNavigation navigation: WKNavigation!, withError error: Error) {
        refresh.endRefreshing()
        let failure = error as NSError
        // Cancelled loads are normal: a second tap, or a link sent to Safari.
        guard failure.domain == NSURLErrorDomain, failure.code != NSURLErrorCancelled else { return }
        failedURL = failure.userInfo[NSURLErrorFailingURLErrorKey] as? URL
        showOffline()
    }

    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        webView.reload()
    }
}

extension SiteViewController: WKUIDelegate {
    func webView(
        _ webView: WKWebView,
        createWebViewWith configuration: WKWebViewConfiguration,
        for action: WKNavigationAction,
        windowFeatures: WKWindowFeatures
    ) -> WKWebView? {
        guard let url = action.request.url else { return nil }
        if url.host == Self.host {
            webView.load(action.request)
        } else if url.scheme == "blob" {
            // The notes export opens a generated page in a new window.
            let popup = WKWebView(frame: .zero, configuration: configuration)
            let page = PopupViewController(webView: popup)
            present(UINavigationController(rootViewController: page), animated: true)
            return popup
        } else {
            openOutside(url)
        }
        return nil
    }

    func webView(
        _ webView: WKWebView,
        runJavaScriptAlertPanelWithMessage message: String,
        initiatedByFrame frame: WKFrameInfo,
        completionHandler: @escaping @MainActor () -> Void
    ) {
        let alert = UIAlertController(title: nil, message: message, preferredStyle: .alert)
        alert.addAction(UIAlertAction(title: "OK", style: .default) { _ in completionHandler() })
        show(alert) { completionHandler() }
    }

    func webView(
        _ webView: WKWebView,
        runJavaScriptConfirmPanelWithMessage message: String,
        initiatedByFrame frame: WKFrameInfo,
        completionHandler: @escaping @MainActor (Bool) -> Void
    ) {
        let alert = UIAlertController(title: nil, message: message, preferredStyle: .alert)
        alert.addAction(UIAlertAction(title: "Cancel", style: .cancel) { _ in completionHandler(false) })
        alert.addAction(UIAlertAction(title: "OK", style: .default) { _ in completionHandler(true) })
        show(alert) { completionHandler(false) }
    }

    func webView(
        _ webView: WKWebView,
        runJavaScriptTextInputPanelWithPrompt prompt: String,
        defaultText: String?,
        initiatedByFrame frame: WKFrameInfo,
        completionHandler: @escaping @MainActor (String?) -> Void
    ) {
        let alert = UIAlertController(title: nil, message: prompt, preferredStyle: .alert)
        alert.addTextField { $0.text = defaultText }
        alert.addAction(UIAlertAction(title: "Cancel", style: .cancel) { _ in completionHandler(nil) })
        alert.addAction(UIAlertAction(title: "OK", style: .default) { [weak alert] _ in
            completionHandler(alert?.textFields?.first?.text ?? "")
        })
        show(alert) { completionHandler(nil) }
    }

    /// WebKit crashes the app if a panel's handler is never called, so answer it
    /// when something else is already on screen.
    private func show(_ alert: UIAlertController, otherwise: () -> Void) {
        if presentedViewController == nil {
            present(alert, animated: true)
        } else {
            otherwise()
        }
    }
}

/// Holds a page the site opens in a new window, with Done and Share buttons.
final class PopupViewController: UIViewController {
    private let webView: WKWebView

    init(webView: WKWebView) {
        self.webView = webView
        super.init(nibName: nil, bundle: nil)
    }

    @available(*, unavailable)
    required init?(coder: NSCoder) { fatalError("init(coder:) is not used") }

    override func loadView() { view = webView }

    override func viewDidLoad() {
        super.viewDidLoad()
        navigationItem.leftBarButtonItem = UIBarButtonItem(barButtonSystemItem: .done, target: self, action: #selector(close))
        navigationItem.rightBarButtonItem = UIBarButtonItem(barButtonSystemItem: .action, target: self, action: #selector(share))
    }

    @objc private func close() { dismiss(animated: true) }

    @objc private func share() {
        webView.createPDF { [weak self] result in
            guard let self, case .success(let data) = result else { return }
            let file = FileManager.default.temporaryDirectory.appendingPathComponent("Bible Study.pdf")
            guard (try? data.write(to: file)) != nil else { return }
            let sheet = UIActivityViewController(activityItems: [file], applicationActivities: nil)
            sheet.popoverPresentationController?.barButtonItem = self.navigationItem.rightBarButtonItem
            self.present(sheet, animated: true)
        }
    }
}
