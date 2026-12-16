cask "feather-desktop" do
  version "0.168.2"
  sha256 "38935a2c2e00a98cd640ef51d79a3262ed36bb99653acfdcad57f6456c825c1b"

  url "https://github.com/dergigi/feather-desktop/releases/download/v#{version}/Feather-macos-arm64.zip"
  name "Feather Desktop"
  desc "Keyboard-driven Nostr client"
  homepage "https://github.com/dergigi/feather-desktop"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on arch: :arm64
  depends_on macos: :sequoia

  app "Feather.app"
end
