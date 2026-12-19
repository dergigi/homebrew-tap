cask "feather-desktop" do
  version "0.171.4"
  sha256 "db25b524cb6fcc6a067e2c86af65f009e1afbf1ff58ec4f92965cdbf1a14fa01"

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
