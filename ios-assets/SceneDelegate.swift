import UIKit
import Capacitor
import GameKit

// Uygulama penceresi: Capacitor'ün sahne şablonu + Hoptos'un kendi ekranı
class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
        guard let windowScene = scene as? UIWindowScene else { return }

        window = UIWindow(windowScene: windowScene)
        window?.rootViewController = HoptosViewController()
        window?.makeKeyAndVisible()

        SceneDelegateProxy.shared.scene(scene, willConnectTo: session, options: connectionOptions)
    }

    func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
        SceneDelegateProxy.shared.scene(scene, openURLContexts: URLContexts)
    }

    func scene(_ scene: UIScene, continue userActivity: NSUserActivity) {
        SceneDelegateProxy.shared.scene(scene, continue: userActivity)
    }
}

class HoptosViewController: CAPBridgeViewController {
    override func capacitorDidLoad() {
        bridge?.registerPluginInstance(HoptosScores())
    }
}

// Dünya sıralaması: Apple Game Center. Sunucu yok, veri Apple'da durur.
@objc(HoptosScores)
public class HoptosScores: CAPPlugin, CAPBridgedPlugin {
    public let identifier = "HoptosScores"
    public let jsName = "HoptosScores"
    public let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "login", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "submit", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "top", returnType: CAPPluginReturnPromise)
    ]
    private var started = false
    private var waiting: [CAPPluginCall] = []

    // Giriş: Game Center açıksa sessizce bağlanır, değilse Apple'ın kendi ekranı çıkar.
    @objc func login(_ call: CAPPluginCall) {
        // force: oyuncu "Bağlan" düğmesine bastı, giriş ekranı yeniden istenir
        let force = call.getBool("force", false)
        DispatchQueue.main.async {
            let player = GKLocalPlayer.local
            if player.isAuthenticated || (self.started && !force) {
                self.answer(call)
                return
            }
            self.started = true
            self.waiting.append(call)
            GKAccessPoint.shared.isActive = false
            player.authenticateHandler = { [weak self] screen, _ in
                DispatchQueue.main.async {
                    guard let self = self else { return }
                    if let screen = screen {
                        self.bridge?.viewController?.present(screen, animated: true)
                        return
                    }
                    let calls = self.waiting
                    self.waiting = []
                    for item in calls { self.answer(item) }
                }
            }
        }
    }

    private func answer(_ call: CAPPluginCall) {
        let player = GKLocalPlayer.local
        call.resolve([
            "ok": player.isAuthenticated,
            "name": player.isAuthenticated ? player.displayName : ""
        ])
    }

    @objc func submit(_ call: CAPPluginCall) {
        let board = call.getString("board", "")
        let score = call.getInt("score", 0)
        guard GKLocalPlayer.local.isAuthenticated, score > 0, !board.isEmpty else {
            call.reject("not signed in")
            return
        }
        GKLeaderboard.submitScore(score, context: 0, player: GKLocalPlayer.local, leaderboardIDs: [board]) { error in
            if let error = error {
                call.reject(error.localizedDescription)
            } else {
                call.resolve(["ok": true])
            }
        }
    }

    @objc func top(_ call: CAPPluginCall) {
        let board = call.getString("board", "")
        let count = max(1, min(100, call.getInt("count", 5)))
        let scope: GKLeaderboard.TimeScope = call.getString("scope", "all") == "week" ? .week : .allTime
        guard GKLocalPlayer.local.isAuthenticated else {
            call.reject("not signed in")
            return
        }
        GKLeaderboard.loadLeaderboards(IDs: [board]) { boards, error in
            guard let found = boards?.first else {
                call.reject(error?.localizedDescription ?? "no leaderboard")
                return
            }
            found.loadEntries(for: .global, timeScope: scope, range: NSRange(location: 1, length: count)) { mine, entries, total, error in
                if let error = error {
                    call.reject(error.localizedDescription)
                    return
                }
                let me = GKLocalPlayer.local.gamePlayerID
                let rows: [[String: Any]] = (entries ?? []).map { entry in
                    return [
                        "rank": entry.rank,
                        "name": entry.player.displayName,
                        "score": entry.score,
                        "me": entry.player.gamePlayerID == me
                    ]
                }
                var data: [String: Any] = ["rows": rows, "total": total]
                if let mine = mine {
                    data["mine"] = ["rank": mine.rank, "name": mine.player.displayName, "score": mine.score, "me": true] as [String: Any]
                }
                call.resolve(data)
            }
        }
    }
}
