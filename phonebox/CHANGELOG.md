# Changelog

## 0.13.8

PhoneBox 0.13.8 ([release](https://github.com/ersinkoc/phonebox/releases/tag/v0.13.8)).

New widget: **Rain radar** (Weather & sky).

- **Rain radar** ([#2648](https://github.com/ersinkoc/phonebox/pull/2648), thanks @ThomS263): the rain of the last two hours around your weather location, animated, with rings at 50 and 100 km. The phone loads the pictures from RainViewer while the page is shown.
- **Approval card: the buttons stay on the screen** ([#2730](https://github.com/ersinkoc/phonebox/issues/2730), [#2732](https://github.com/ersinkoc/phonebox/pull/2732), thanks @mr-mihu): a long description now scrolls, instead of pushing Deny and Allow out of reach.
- **Theme: Liquid Glass** ([#2731](https://github.com/ersinkoc/phonebox/pull/2731), thanks @AnPhamSF): Settings › Display › Theme. Clear glass cards without live blur, so it stays smooth on slow phones.
- **Stocks** (thanks @jacklu333333): Korean (`kr`) and Taiwanese (`tw`) symbols, and Yahoo as another **Quote source**; Tencent stays the default ([#2524](https://github.com/ersinkoc/phonebox/pull/2524)). The list is grouped by market, and charts can rotate through a long watchlist, off by default ([#2525](https://github.com/ersinkoc/phonebox/pull/2525)).
- **GitHub: your contributions calendar** ([#2663](https://github.com/ersinkoc/phonebox/pull/2663), thanks @jacklu333333), as another layout of the widget.
- **Display brightness: follow the room's light** ([discussion 2703](https://github.com/ersinkoc/phonebox/discussions/2703), [#2718](https://github.com/ersinkoc/phonebox/pull/2718), thanks @Barkinozer): the phone's light sensor sets the monitor's level. An option of the widget, off by default. Please tell us how it does in your room.
- **Spotify library: search** ([#2724](https://github.com/ersinkoc/phonebox/pull/2724), thanks @ThomS263): an optional field that opens Spotify's web search on the computer. Works with Spotify Free.
- **Open it on the computer with a tap**, off by default: a calendar event's own page from Agenda and Next up ([#2523](https://github.com/ersinkoc/phonebox/pull/2523)), and an entry with a web address from a Pushed value list ([#2497](https://github.com/ersinkoc/phonebox/pull/2497), both thanks @jacklu333333).
- **Media remote: artwork** ([#1086](https://github.com/ersinkoc/phonebox/issues/1086), [#2713](https://github.com/ersinkoc/phonebox/pull/2713), thanks @metergames), an option, off by default.
- **Synced lyrics follow players that give no song length** ([#2706](https://github.com/ersinkoc/phonebox/pull/2706), thanks @aktastarik), such as BitChord.
- **Metric tile: GPU memory as a second line** ([#2687](https://github.com/ersinkoc/phonebox/pull/2687)), an option, and **the playback position reads as time** on Control Deck tiles ([#2721](https://github.com/ersinkoc/phonebox/pull/2721), both thanks @jacklu333333).
- **App update** ([#2714](https://github.com/ersinkoc/phonebox/issues/2714), [#2716](https://github.com/ersinkoc/phonebox/pull/2716), thanks @NetDreamTV): with two phones, an up-to-date one no longer hides the update from the other.
- **Device batteries: sleeping Logitech devices stay in the list** ([#2712](https://github.com/ersinkoc/phonebox/issues/2712), [#2717](https://github.com/ersinkoc/phonebox/pull/2717), thanks @steffeeen-ops) for up to 12 hours, also as a gauge.
- **AI sessions: GitHub Copilot** ([#2729](https://github.com/ersinkoc/phonebox/issues/2729), [#2733](https://github.com/ersinkoc/phonebox/pull/2733), thanks @robertoan66): a question left for a day no longer counts as waiting.
- **WorkBuddy** (thanks @elong365): a row says what it waits for, and a fourth light shows a prompt that needs you ([#2675](https://github.com/ersinkoc/phonebox/pull/2675)); three preset tiers for the switches ([#2669](https://github.com/ersinkoc/phonebox/pull/2669)); a form card belongs to its session ([#2667](https://github.com/ersinkoc/phonebox/pull/2667)); the form hook to paste, with a check whether it is in place ([#2727](https://github.com/ersinkoc/phonebox/pull/2727)); the self-check card shows the port ([#2668](https://github.com/ersinkoc/phonebox/pull/2668)).
- **Appearance: rounder keys and rows in round cards** ([#2742](https://github.com/ersinkoc/phonebox/pull/2742), thanks @sammyyakk), where both a corner radius and an inner padding are set.
- **Page titles** ([#2633](https://github.com/ersinkoc/phonebox/pull/2633), thanks @jacklu333333): a template's title follows the language, and one you typed stays as it is.
- **Next up**: the bottom of a "g" in the title is no longer cut off ([#2723](https://github.com/ersinkoc/phonebox/pull/2723), thanks @rachitst).
- **READMEs and guide** (thanks @sammyyakk): install steps for Linux and macOS, a section for the phone mic, and in every language a note that PhoneBox is published only here.

## 0.13.7

PhoneBox 0.13.7 ([release](https://github.com/ersinkoc/phonebox/releases/tag/v0.13.7)).

- **Thick sliders** ([discussion 2703](https://github.com/ersinkoc/phonebox/discussions/2703), [#2707](https://github.com/ersinkoc/phonebox/pull/2707), thanks @Barkinozer): Settings › Display › **Thick sliders** draws the panel's sliders as wide bars, easier to hit on a small or old screen. Off by default. Not yet tried on a real phone: please tell us how it feels. In the white theme, the volume slider in Now playing can be seen again.
- **Media remote** ([#1086](https://github.com/ersinkoc/phonebox/issues/1086), thanks @Mtatle and @metergames): an optional **Playback position** with seeking, where the player allows it ([#2702](https://github.com/ersinkoc/phonebox/pull/2702)), and on Windows the apps' icons in the source picker ([#2697](https://github.com/ersinkoc/phonebox/pull/2697)).
- **OBS mixer: choose the sources to show, and their order** ([#2685](https://github.com/ersinkoc/phonebox/issues/2685), [#2693](https://github.com/ersinkoc/phonebox/pull/2693), thanks @Arianshabaani and @tuandtb0801). Empty shows all of them, as before.
- **Emergency buttons: hold to activate** ([#2686](https://github.com/ersinkoc/phonebox/issues/2686), [#2692](https://github.com/ersinkoc/phonebox/pull/2692), thanks @Arianshabaani and @tuandtb0801), an option of each widget, off by default. Unmuting stays a single tap.
- **Mirror with scrcpy** ([#2679](https://github.com/ersinkoc/phonebox/issues/2679), [#2682](https://github.com/ersinkoc/phonebox/pull/2682), thanks @Twilight0): a button in the computer's Settings for each phone connected over ADB, if scrcpy is installed.
- **NAS: Proxmox VE** ([discussion 2678](https://github.com/ersinkoc/phonebox/discussions/2678), thanks @jolypas, who also tried it on a real server): how many nodes of a cluster are up ([#2696](https://github.com/ersinkoc/phonebox/pull/2696)), and the CPU tile says that it shows the busiest node, with its number of CPUs ([#2705](https://github.com/ersinkoc/phonebox/pull/2705)).
- **Homebrew on macOS** ([#2591](https://github.com/ersinkoc/phonebox/issues/2591), [#2688](https://github.com/ersinkoc/phonebox/pull/2688), thanks @Smatjoy and @mehmetnadir): see [README](README.md) for the two commands. Please tell us how the first start goes.
- **iPhone app** ([#2526](https://github.com/ersinkoc/phonebox/pull/2526), thanks @jacklu333333): more of the panel works there, such as the phone's battery and clipboard, and the panel fills the whole screen.
- **Calendars** (thanks @dholakashyap): dates that a feed adds to a series one by one are listed ([#2689](https://github.com/ersinkoc/phonebox/pull/2689)), and a series whose end has no time zone no longer loses its last day or gets one too many ([#2690](https://github.com/ersinkoc/phonebox/pull/2690)).
- **Phone bridge: clipboard sharing** ([#2699](https://github.com/ersinkoc/phonebox/pull/2699), thanks @rachitst) runs as another type of Android service. Nothing should look different; a report from Android 14 or 15 with a Mac is welcome.
- **Now playing**: on Linux and macOS, an app you leave out in Settings stays left out when a reading fails at that moment ([#2704](https://github.com/ersinkoc/phonebox/pull/2704)). The bottom of a "g" in a song's title is no longer cut off ([#2705](https://github.com/ersinkoc/phonebox/pull/2705)).
- **For builders** ([#2698](https://github.com/ersinkoc/phonebox/pull/2698), thanks @rachitst): the `play` build of the Android app has no Contacts permission. The APK here stays as it was.

## 0.13.5

First version of the app, with PhoneBox 0.13.5 ([release](https://github.com/ersinkoc/phonebox/releases/tag/v0.13.5)).
