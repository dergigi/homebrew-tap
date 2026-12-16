cask "feather-desktop" do
  version "0.171.3"
  sha256 "9cf5d926afcb400d0cb7f32e8246328f553a65725abf27f5b5ed34b6a8dead3a"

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
