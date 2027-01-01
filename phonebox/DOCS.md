# PhoneBox Agent (unofficial)

## Connect a phone

1. Start the app, turn on **Show in sidebar** and open **PhoneBox**.
2. In PhoneBox's settings turn on **Wi-Fi**, save, and press **Restart to apply**.
3. On the phone (Android 5 or later) install the PhoneBox app from the
   [release page](https://github.com/ersinkoc/phonebox/releases/latest).
4. Pair the phone with the QR code. Phone and server must be on the same network.

USB does not work here: use Wi-Fi.

## Show a Home Assistant dashboard

Use PhoneBox's **Home Assistant dashboard** widget (Android 7 or later). PhoneBox explains it in
[HOME-ASSISTANT.md](https://github.com/ersinkoc/phonebox/blob/main/docs/HOME-ASSISTANT.md). A Home Assistant user made for
the panel, without administrator rights and limited to the local network, is the safest choice.

## Move from another PhoneBox agent

Export the pages there and import them here in **Settings › Pages**. Then enter the Home Assistant address and token
again, and pair the phones again. Stop the other agent first if it runs on this same server: both need port 8766.

## Ports

| Port | Used for | Who can connect |
|---|---|---|
| 8766 | Phones, over Wi-Fi | Your network, after pairing. Never open it to the Internet |
| 8770 | The agent itself | Only this server |
| 8772 | The page in the sidebar | Only the Supervisor |

The app always puts the agent back on port 8770 when it starts: a change to **Local port** in PhoneBox's settings does not
last.

## Updates

Update the app in Home Assistant, not the agent in PhoneBox's settings. If you use **automatic updates**, know that
PhoneBox changes quickly.

The app on the phone is updated **from the phone**. Put PhoneBox's own **Clock** widget on one of its pages, with the
status line on: the update notice appears there, and nowhere else. Tap it, allow PhoneBox to install apps (the first
time) and confirm. Unpin the panel first. The update button in PhoneBox's settings needs USB or ADB, which this app does not
have: it only tells you to tap the notice on the phone.

## Problems

- **The page does not open**: look at the app's log. If port 8772 is used by something else, the app stops and says so.
- **The page opens but something in it does not work**: open an
  [issue](https://github.com/marcolinux46/ha-app-phonebox/issues) with both versions. The phones keep working meanwhile.
- **The phone does not connect**: check that Wi-Fi is on in PhoneBox's settings and that the phone reaches the server.
