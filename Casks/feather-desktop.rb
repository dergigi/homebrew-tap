cask "feather-desktop" do
  version "0.166.0"
  sha256 "8c02f53cc3674bd0085c9de59781561ada58aa83a5db8d62d2d916a9b7b095e0"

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
