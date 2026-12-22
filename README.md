# Homebrew tap

## Observatory for Syncthing

[Observatory](https://github.com/dergigi/syncthing-observatory) opens a read-only dashboard for your Syncthing devices in your browser.

```sh
brew install dergigi/tap/syncthing-observatory
syncthing-observatory
```

## Desktop apps

Install [Feather Desktop](https://github.com/dergigi/feather-desktop) on Apple Silicon with macOS 15 or later.

```sh
brew install --cask dergigi/tap/feather-desktop
```

Install [Goop](https://goop.dergigi.com/) on Apple Silicon or Intel.

```sh
brew install --cask dergigi/tap/goop
```

If you installed Goop from `dergigi/goop`, you can keep using that tap. Use fully qualified names when both taps are installed.

Both casks download the original GitHub release assets. The apps are ad hoc signed and Apple hasn't notarized them. macOS may ask for approval on first launch.

## Updates

Run `brew update` followed by the upgrade command for your app.

```sh
brew upgrade dergigi/tap/syncthing-observatory
brew upgrade --cask dergigi/tap/feather-desktop
brew upgrade --cask dergigi/tap/goop
```

The Update tap workflow checks for stable releases hourly and supports manual runs. It hashes the tagged source archive for new Observatory releases. It compares release checksums with GitHub asset digests before updating either cask.

## Maintenance

```sh
python3 -m unittest discover -s script
python3 script/update.py feather-desktop
python3 script/update.py goop
python3 script/update.py syncthing-observatory
```
