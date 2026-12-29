# Changelog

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
