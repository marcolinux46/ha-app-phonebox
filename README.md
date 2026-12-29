# PhoneBox app for Home Assistant (unofficial)

Runs the agent of [PhoneBox](https://github.com/ersinkoc/phonebox) on your Home Assistant server, so an old Android phone
or tablet can be a wall or desk panel without a computer left on. The settings open from the Home Assistant sidebar.

> **Unofficial.** PhoneBox is made by [Ersin Koç](https://github.com/ersinkoc). This repository only packages its Linux
> agent. Report problems with the app here, not to PhoneBox.

*[Leggi in italiano](README.it.md)*

## Install

You need Home Assistant OS, on a 64-bit PC or ARM board.

1. In Home Assistant open **Settings › Apps**, then the app store, its three-dot menu and **Repositories**.
2. Add `https://github.com/marcolinux46/ha-app-phonebox`.
3. Install **PhoneBox Agent (unofficial)**, start it, and turn on **Show in sidebar**.

How to connect a phone is in the app's [documentation](phonebox/DOCS.md).

## Updates

Every three hours a workflow looks for a new PhoneBox release. When there is one, at least six hours old, it:

1. checks the download against PhoneBox's checksums, and its GitHub attestation (built by PhoneBox's release workflow);
2. builds the app for `amd64` and `aarch64`;
3. [tries it](tests/test_app.py) on both: the settings page in a browser through a stand-in ingress, saving, restarting,
   the Wi-Fi port, and who may connect;
4. publishes it only if everything passes. Home Assistant then shows the update, with PhoneBox's own release notes.

The version is PhoneBox's. A fourth number, as in `0.13.5.1`, means that only the packaging changed.

## Security

Read this before you install it.

- **The agent can run commands**: PhoneBox's shortcuts and command widgets run programs. Here they run inside the app's
  container, as a user without administrator rights. The container shares the server's network.
- **PhoneBox's documentation advises against putting its settings page behind a proxy**, because the page has no login of
  its own. This app does put it behind one: Home Assistant's ingress. It accepts connections only from the Supervisor,
  after Home Assistant has checked the login, and the page is shown to administrators only. So **a Home Assistant
  administrator can also run commands in the container**. If your Home Assistant can be reached from the Internet, turn on
  multi-factor authentication for its administrators.
- The agent does not get the Supervisor's token, and the app asks for no Home Assistant or Supervisor permissions.
- The phones use PhoneBox's own Wi-Fi port, 8766, with its encryption and pairing. Never open it to the Internet.

## What it stores and sends

- **Stores**, in the app's data and in its backups: the PhoneBox settings, with the keys and tokens you enter (such as a
  Home Assistant token), the pairings and the agent's log.
- **Sends**: nothing of its own. The agent asks GitHub for new PhoneBox releases and contacts the services of the
  widgets you use, as listed in PhoneBox's [PRIVACY.md](https://github.com/ersinkoc/phonebox/blob/main/PRIVACY.md).

## What does not work here

What needs a USB cable, a desktop or programs of your computer: pairing over USB, now playing, volume, keys, the
trackpad, AI sessions and quotas. For those, keep an agent on the computer: one phone can use both.

## License

[MIT](LICENSE). PhoneBox is MIT too, © Ersin KOÇ: its [license](phonebox/PHONEBOX-LICENSE) and third-party notices are in
the image.
