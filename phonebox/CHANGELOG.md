# Changelog

## 0.13.11

PhoneBox 0.13.11 ([release](https://github.com/ersinkoc/phonebox/releases/tag/v0.13.11)).

- **Shortcut keys: Hold to activate and Hide label** ([#2871](https://github.com/ersinkoc/phonebox/issues/2871), [#2872](https://github.com/ersinkoc/phonebox/issues/2872), [#2882](https://github.com/ersinkoc/phonebox/pull/2882), thanks @Devhoss): a key can ask to be held for half a second, so a stray tap does nothing, also on the Control Deck pads. Another option shows only its icon. Both are off by default and in the key's own settings.
- **Emergency mute: one button for off and on** ([#2830](https://github.com/ersinkoc/phonebox/issues/2830), [#2890](https://github.com/ersinkoc/phonebox/pull/2890), thanks @tuandinh0801): the second press opens only the microphones and speakers the first one switched off. A second option shows only the icon. Both are off by default.
- **Do-not-disturb on Linux** ([#2876](https://github.com/ersinkoc/phonebox/pull/2876), thanks @jacklu333333): a Control Deck binding for GNOME and KDE Plasma, shown on *Focus profiles* with its state. Tried on Plasma; reports from GNOME are welcome.
- **AI sessions** (thanks @jacklu333333 and @ArkTarusov): *Hidden tools* leaves the tools you tick out of the widget ([#2804](https://github.com/ersinkoc/phonebox/pull/2804)), and rows that don't change are no longer drawn again ([#2880](https://github.com/ersinkoc/phonebox/pull/2880)).
- **Theme: Liquid Glass** ([#2821](https://github.com/ersinkoc/phonebox/pull/2821), thanks @AnPhamSF): the glass now moves with the page, on more kinds of cards and also with the album's colours. It draws only while something moves, and phones that can't keep up get the still glass as before.
- **Pomodoro: start and pause by tapping the time** ([#2832](https://github.com/ersinkoc/phonebox/issues/2832), [#2836](https://github.com/ersinkoc/phonebox/pull/2836), thanks @tuandinh0801), an option, off by default.
- **Synced lyrics** ([#2863](https://github.com/ersinkoc/phonebox/pull/2863), thanks @cuongmc2407): songs in videos uploaded by another channel are found too.
- **Camera** ([#2883](https://github.com/ersinkoc/phonebox/pull/2883), thanks @Gianlu1107): enlarge it with Enter or Space, and the focus comes back when it closes.
- **App update over Wi-Fi** ([#2822](https://github.com/ersinkoc/phonebox/pull/2822), thanks @longforus): on phones whose installer never answers, such as Meizu's, the update opens the installer another way. Settings says what to do for a phone that is only on Wi-Fi.
- **AI quotas: Antigravity** ([#2840](https://github.com/ersinkoc/phonebox/issues/2840), [#2848](https://github.com/ersinkoc/phonebox/pull/2848), thanks @mehmetnadir; [#2827](https://github.com/ersinkoc/phonebox/pull/2827), thanks @bcamarneiro): Ultra is shown as Ultra, and `agy` is found in `~/.local/bin`.
- **Less work for the phone**: a silent Spectrum stops drawing ([#2833](https://github.com/ersinkoc/phonebox/issues/2833), [#2834](https://github.com/ersinkoc/phonebox/pull/2834), thanks @tznOG), and a paused track, the night clock and the screen brightness are only touched when they change ([#2851](https://github.com/ersinkoc/phonebox/pull/2851), [#2853](https://github.com/ersinkoc/phonebox/pull/2853), [#2857](https://github.com/ersinkoc/phonebox/pull/2857), thanks @ArkTarusov).
- **Phone queue** ([#2867](https://github.com/ersinkoc/phonebox/pull/2867), thanks @Gianlu1107): it scrolls to the playing track, keeps the keyboard focus and doesn't read under the night screen.
- **Plugins** ([#2869](https://github.com/ersinkoc/phonebox/pull/2869), thanks @Gianlu1107): a plugin whose recovery mark can't be saved stays closed and says so.
- **Community add-ons**: Spectrum for PhoneBox ([#2865](https://github.com/ersinkoc/phonebox/pull/2865), thanks @ArkTarusov), and a newer Dekko row ([#2860](https://github.com/ersinkoc/phonebox/pull/2860), thanks @Aryan-Techie).

## 0.13.10

PhoneBox 0.13.10 ([release](https://github.com/ersinkoc/phonebox/releases/tag/v0.13.10)).

- **Task board: Todoist** ([#2806](https://github.com/ersinkoc/phonebox/pull/2806), thanks @bernardonogueira8): your inbox, what is due today, what is planned or all tasks. Connect it in Settings › Connections › Todoist. Completing a task from the phone and opening it on the computer are options, off by default.
- **Clock: Flip clock and Seven-segment** ([#2813](https://github.com/ersinkoc/phonebox/pull/2813), thanks @metergames), two more choices of the *Look* option.
- **Media remote: Slim strip** ([#2751](https://github.com/ersinkoc/phonebox/pull/2751), thanks @jacklu333333): buttons, position and volume in one row, one grid unit tall. Choose it under *Layout*.
- **Pages one below the other** ([#2784](https://github.com/ersinkoc/phonebox/issues/2784), [#2790](https://github.com/ersinkoc/phonebox/pull/2790), thanks @sammyyakk): Settings › Display › *Direction of the pages*. Side by side stays the default.
- **Custom HTML: your own pictures** ([#2815](https://github.com/ersinkoc/phonebox/pull/2815), thanks @metergames): upload PNG or WebP pictures for a widget in Settings and use them in its HTML.
- **Taps** ([#2802](https://github.com/ersinkoc/phonebox/pull/2802), thanks @sammyyakk): after a cold start of the app they no longer wait, and two quick taps both count.
- **Pairing over Wi-Fi** ([#2794](https://github.com/ersinkoc/phonebox/issues/2794), [#2799](https://github.com/ersinkoc/phonebox/pull/2799), thanks @sammyyakk): one button turns Wi-Fi on, restarts the agent if needed and shows the code. A code that ran out can be renewed in the same window.
- **USB with several Windows accounts** ([#1361](https://github.com/ersinkoc/phonebox/issues/1361), [#2810](https://github.com/ersinkoc/phonebox/pull/2810), thanks @metergames): the phone follows the account that is in use. On Android 5 and 6 it also comes back when its first setup failed ([#2814](https://github.com/ersinkoc/phonebox/pull/2814), thanks @metergames).
- **GitHub** ([#2728](https://github.com/ersinkoc/phonebox/pull/2728), thanks @elong365): tapping a counter filters the lists, and long lists scroll.
- **Smart Stack** ([#2823](https://github.com/ersinkoc/phonebox/pull/2823)): a quick swipe also counts while the phone is busy.
- **Page overview** ([#2816](https://github.com/ersinkoc/phonebox/issues/2816), [#2818](https://github.com/ersinkoc/phonebox/pull/2818), thanks @tuandinh0801): the small pictures keep their width on older iPads and iPhones, and turning the device rebuilds the page once.
- **Orientation** ([#2807](https://github.com/ersinkoc/phonebox/issues/2807), [#2811](https://github.com/ersinkoc/phonebox/pull/2811)): the app no longer turns Android's auto-rotate back on when it is off.
- **High contrast for e-ink** ([#2273](https://github.com/ersinkoc/phonebox/issues/2273), [#2817](https://github.com/ersinkoc/phonebox/pull/2817), thanks @psgonzalogr): the event under way, the idle player and the lines around buttons are black instead of grey.
- **WorkBuddy · Today** ([#2812](https://github.com/ersinkoc/phonebox/pull/2812), thanks @elong365): the label and the count have a line each.
- **Start of the panel** ([#2808](https://github.com/ersinkoc/phonebox/pull/2808), thanks @Gianlu1107): the check that notices a panel that did not start counts only the time it was on screen.
- **Agent** ([#2826](https://github.com/ersinkoc/phonebox/pull/2826), [#2841](https://github.com/ersinkoc/phonebox/pull/2841)): a part of the agent that fails starts again on its own instead of ending the agent, and an address that is not meant for the phone is refused on the phone's connection.

## 0.13.9

PhoneBox 0.13.9 ([release](https://github.com/ersinkoc/phonebox/releases/tag/v0.13.9)).

- **Theme: Tiles** ([#2758](https://github.com/ersinkoc/phonebox/issues/2758), [#2779](https://github.com/ersinkoc/phonebox/pull/2779), [#2786](https://github.com/ersinkoc/phonebox/pull/2786), thanks @sammyyakk): Settings › Display › Theme. Flat tiles whose colours all come from your accent colour, with text that stays readable whatever you pick. **Light or dark** below it can follow the phone or the sun. A key's icon wears the key's colour, a key that is on is filled with the accent, and one with a long press fills up while you hold it. Please tell us what you think of it.
- **Theme: Liquid Glass** ([#2747](https://github.com/ersinkoc/phonebox/pull/2747), [#2748](https://github.com/ersinkoc/phonebox/pull/2748), [#2750](https://github.com/ersinkoc/phonebox/pull/2750), thanks @sammyyakk): folds of light behind the cards, which now bend them, or your wallpaper, along their edges. No live blur, so swiping stays smooth on slow phones.
- **Now playing: Look** ([#2760](https://github.com/ersinkoc/phonebox/issues/2760), [#2761](https://github.com/ersinkoc/phonebox/pull/2761), [#2789](https://github.com/ersinkoc/phonebox/pull/2789), thanks @sammyyakk): *Cover behind everything*, *One row*, or a *Vinyl record*, a *Progress ring* or a *Cassette* around the cover. *Classic* stays the default.
- **Clock: Look** ([#2756](https://github.com/ersinkoc/phonebox/issues/2756), [#2757](https://github.com/ersinkoc/phonebox/pull/2757), thanks @sammyyakk): *Hour and minute bar* or *Binary*. *Digits* stays the default.
- **Cards glide to their new place** ([#2764](https://github.com/ersinkoc/phonebox/issues/2764), [#2765](https://github.com/ersinkoc/phonebox/pull/2765), thanks @sammyyakk) when you arrange a page on the computer with the phone in view. Not with reduced motion, on e-ink or in Liquid Glass.
- **AI sessions: Markdown in the conversation** ([#2745](https://github.com/ersinkoc/phonebox/pull/2745), thanks @anveshthakur): headings, lists, tables and code are drawn as such.
- **Stocks: open a symbol's page on the computer with a tap** ([#2755](https://github.com/ersinkoc/phonebox/pull/2755), thanks @jacklu333333), an option, off by default. It opens Yahoo's or Tencent's page in the computer's browser.
- **Now playing: Amazon Music by its name** ([#2763](https://github.com/ersinkoc/phonebox/issues/2763), [#2766](https://github.com/ersinkoc/phonebox/pull/2766), thanks @dvdpmp07-ops), also in the choice of apps.
- **Device batteries on Linux** ([#2770](https://github.com/ersinkoc/phonebox/pull/2770), thanks @tznOG): a wireless receiver's device is listed once, not twice.
- **Rules** (thanks @tznOG): a rule for a page that is switched off no longer opens another one ([#2771](https://github.com/ersinkoc/phonebox/pull/2771)), and the sentence that describes a rule keeps the full stops of your own names ([#2767](https://github.com/ersinkoc/phonebox/pull/2767)). It also says the wait of an *Always* rule and the hold as the computer applies it ([#2788](https://github.com/ersinkoc/phonebox/pull/2788)).
- **Pairing in Settings** (thanks @tznOG): a double click no longer starts two pairings ([#2775](https://github.com/ersinkoc/phonebox/pull/2775)), the countdown goes on when the computer answers slowly, a code taken in its last second counts, and Revoke can be tried again after it failed ([#2780](https://github.com/ersinkoc/phonebox/pull/2780), [#2782](https://github.com/ersinkoc/phonebox/pull/2782)).
- **Settings › Pages** (thanks @tznOG): a dropped widget keeps its size where it fits ([#2776](https://github.com/ersinkoc/phonebox/pull/2776)), a search lists the best match first ([#2773](https://github.com/ersinkoc/phonebox/pull/2773)), the page tabs stay where you scrolled them ([#2781](https://github.com/ersinkoc/phonebox/pull/2781)), and the setup guide's look buttons wait for the save ([#2774](https://github.com/ersinkoc/phonebox/pull/2774)).
- **Settings file** ([#2768](https://github.com/ersinkoc/phonebox/pull/2768), thanks @tznOG): a mistyped `gameMode` counts as off instead of stopping the whole file from loading.
- **Page dots** ([#2752](https://github.com/ersinkoc/phonebox/pull/2752), thanks @sammyyakk): no green glow around the current page.
- **Docs** (thanks @tznOG): the way out of the plugins' safe mode ([#2772](https://github.com/ersinkoc/phonebox/pull/2772)), and corrections to the integration guide ([#2777](https://github.com/ersinkoc/phonebox/pull/2777)).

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
