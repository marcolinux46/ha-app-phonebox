# App PhoneBox per Home Assistant (non ufficiale)

Esegue l'agent di [PhoneBox](https://github.com/ersinkoc/phonebox) sul server di Home Assistant: un vecchio telefono o
tablet Android diventa un pannello da parete o da scrivania senza tenere acceso un computer. Le impostazioni si aprono
dalla barra laterale di Home Assistant.

> **Non ufficiale.** PhoneBox è di [Ersin Koç](https://github.com/ersinkoc). Questo repository ne impacchetta soltanto
> l'agent per Linux: segnala qui i problemi dell'app, non a PhoneBox.

## Installazione

Serve Home Assistant OS, su PC a 64 bit o su scheda ARM.

1. In Home Assistant apri **Impostazioni › App**, poi il negozio delle app, il menu con i tre puntini e **Repository**.
2. Aggiungi `https://github.com/marcolinux46/ha-app-phonebox`.
3. Installa **PhoneBox Agent (unofficial)**, avviala e attiva **Mostra nella barra laterale**.

Per collegare un telefono vedi la [documentazione](phonebox/DOCS.md) (in inglese).

## Sicurezza

- **L'agent può eseguire comandi**, dentro il contenitore dell'app e con un utente senza diritti di amministratore.
- **La documentazione di PhoneBox sconsiglia di mettere la pagina delle impostazioni dietro un proxy**, perché non ha un
  proprio accesso. Quest'app la mette dietro l'ingress di Home Assistant: risponde solo al Supervisor, dopo l'accesso a
  Home Assistant, ed è visibile ai soli amministratori. Quindi **un amministratore di Home Assistant può anche eseguire
  comandi nel contenitore**. Se il tuo Home Assistant è raggiungibile da Internet, attiva l'autenticazione a più fattori.
- I telefoni usano la porta Wi-Fi di PhoneBox, la 8766. Non aprirla mai verso Internet.

Aggiornamenti, dati salvati e limiti sono descritti nel [README in inglese](README.md).
