mkdir -p out; adb install -r build/outputs/apk/debug/*.apk
adb shell pm grant online.kora247.app android.permission.POST_NOTIFICATIONS
adb shell am start -n online.kora247.app/.WidgetPreview; sleep 26; adb exec-out screencap -p > out/widget.png; adb shell dumpsys notification --noredact | grep -A12 'pkg=online.kora247\|online.kora247.app' | head -60 > out/notif.txt; adb logcat -d | grep 'Kora247\|NotificationService' | tail -30 >> out/notif.txt; adb shell run-as online.kora247.app cat shared_prefs/k.xml >> out/notif.txt; adb shell cmd statusbar expand-notifications; sleep 3; adb exec-out screencap -p > out/notif.png; adb shell cmd statusbar collapse
adb shell input keyevent HOME; sleep 3; adb shell cmd statusbar expand-notifications; sleep 2; adb shell cmd statusbar expand-notifications; sleep 4; adb exec-out screencap -p > out/shade.png; adb shell input swipe 540 650 540 900 600; sleep 3; adb exec-out screencap -p > out/shade2.png; if git log -1 --format=%s | grep -q quick; then exit 0; fi; adb shell cmd statusbar collapse; adb shell am start -n online.kora247.app/.CardPreview; sleep 5; adb exec-out screencap -p > out/cards.png
adb shell locksettings set-pin 1111; adb shell input keyevent 26; sleep 2; adb shell input keyevent 26; sleep 3; adb exec-out screencap -p > out/lock.png; adb shell wm dismiss-keyguard; sleep 2; adb shell input text 1111; adb shell input keyevent 66; sleep 2; adb shell locksettings clear --old 1111; adb shell wm dismiss-keyguard; sleep 2; adb shell input keyevent 82; sleep 1
adb shell am start -n online.kora247.app/.MainActivity; sleep 1; adb exec-out screencap -p > out/start.png; sleep 8; adb exec-out screencap -p > out/app.png
adb shell pm clear online.kora247.app >/dev/null; adb shell am start -n online.kora247.app/.MainActivity; sleep 10; tap(){ adb shell uiautomator dump /sdcard/u.xml >/dev/null; adb pull /sdcard/u.xml /tmp/u.xml >/dev/null; cp /tmp/u.xml out/u.xml; XY=$(python3 find.py "$1"); for z in 1 2 3 4 5 6; do [ -n "$XY" ] && break; sleep 4; adb shell uiautomator dump /sdcard/u.xml >/dev/null; adb pull /sdcard/u.xml /tmp/u.xml >/dev/null; XY=$(python3 find.py "$1"); done; echo "tap $1 $XY" >> out/taps.txt; adb shell input tap $XY; sleep ${2:-2}; }
adb shell pm revoke online.kora247.app android.permission.POST_NOTIFICATIONS; adb shell am start -n online.kora247.app/.MainActivity; sleep 8
tap 'الأهلي'; tap 'المصري'; tap 'يلا بينا' 5; adb exec-out screencap -p > out/team.png; tap 'Allow' 6; adb exec-out screencap -p > out/team2.png
S(){ adb exec-out screencap -p > out/$1.png; }
p(){ adb shell input tap $1 $2; sleep ${3:-3}; }   # places on the 1080x2400 test phone (the countdown never lets uiautomator rest)
p 540 2270; S news; p 540 560 5; S read; adb shell input keyevent BACK; sleep 2; S back; p 115 2270; S more; p 540 1332 6; S videos; p 780 900 10; S video; adb shell input keyevent BACK; sleep 2; adb shell input keyevent BACK; sleep 2
p 540 1030; S look; p 780 1700; p 962 2270; S red; p 115 2270; p 540 1030; p 300 1700; p 962 2270; S blue; p 115 2270; p 540 877; p 540 740 2; adb shell input text 'app-test@kora247.online'; sleep 1; S type; adb shell input keyevent BACK; sleep 1; p 540 900 6; S save
adb shell am start -a android.intent.action.VIEW -d 'https://kora247.online/m/?a=3#match/1612327' -n online.kora247.app/.MainActivity; sleep 5; S match; adb shell input keyevent BACK; sleep 1; adb shell input keyevent BACK; sleep 1; adb shell input keyevent BACK; sleep 2; S out; adb shell am start -n online.kora247.app/.MainActivity; sleep 3; S again
adb shell svc wifi disable; adb shell svc data disable; adb shell am force-stop online.kora247.app; sleep 2; adb shell am start -n online.kora247.app/.MainActivity; sleep 8; S offline; adb shell svc wifi enable; adb shell svc data enable; sleep 12; adb logcat -d | grep 'Kora247' | tail -40 > out/page.txt
adb shell run-as online.kora247.app cat shared_prefs/k.xml >> out/taps.txt; adb shell input keyevent HOME; adb logcat -c
python3 - <<'P'
import fcm, time
M = "https://kora247.online/m/?a=3#match/1612327"
print(fcm.send("g", ["masry", "ittihad"], "⚽ تجربة: هدف المصري!", "المصري 1 - 0 الاتحاد السكندري • د23", M, "t4", ttl=60, card={"hs": "masry", "as": "ittihad", "hn": "المصري", "an": "الاتحاد السكندري", "m": "0 - 1", "s": "د23"})); print(fcm.send("x", ["masry"], ttl=60)); print(fcm.send("l", ["masry"], "لا يظهر", "المصري هنا أهداف فقط", M, "t9", ttl=60))
P
sleep 20; adb shell dumpsys notification --noredact | grep 'NotificationRecord' | grep kora > out/push.txt; adb logcat -d | grep -i 'Kora247\|FirebaseMess\|FCM\|RingtonePlayer\|NuPlayer\|MediaPlayer' | tail -40 >> out/push.txt; adb shell dumpsys notification --noredact | grep "NotificationChannel{mId='[a-z]*4'" | cut -c1-260 | sort -u >> out/push.txt; adb shell cmd statusbar expand-notifications; sleep 3; adb exec-out screencap -p > out/push.png; adb shell input tap 962 707; sleep 2; adb exec-out screencap -p > out/push2.png; adb shell cmd statusbar collapse; adb shell am start -n online.kora247.app/.MainActivity; sleep 3; echo "left after opening: $(adb shell dumpsys notification --noredact | grep 'NotificationRecord(' | grep -c 'kora247.*id=3')" >> out/push.txt
# an older set inside the app must take the site's set by itself after a short leave
adb shell input keyevent HOME; sleep 5; adb shell am start -n online.kora247.app/.MainActivity; sleep 5; adb exec-out screencap -p > out/renew.png
adb logcat -d | grep -i "kora247\|AndroidRuntime" | tail -80 > out/log.txt
# the real (shrunk) build, signed here with a throw-away key: opens, and its widget lands on the home screen
adb uninstall online.kora247.app; sleep 2; adb shell input keyevent BACK
keytool -genkeypair -keystore /tmp/t.jks -storepass android -alias t -keyalg RSA -dname CN=t
cp out/kora247-unsigned.apk /tmp/r.apk; java -jar out/apksigner.jar sign --ks /tmp/t.jks --ks-pass pass:android /tmp/r.apk; adb install /tmp/r.apk > out/install.txt 2>&1; adb logcat -c
adb shell am start -n online.kora247.app/.MainActivity; sleep 20; adb exec-out screencap -p > out/release.png
adb root; sleep 5; adb shell input keyevent HOME; sleep 2; adb shell am start -n online.kora247.app/.AddWidgetActivity; sleep 6; adb exec-out screencap -p > out/pin.png
adb shell uiautomator dump /sdcard/u.xml; adb pull /sdcard/u.xml /tmp/u.xml
python3 find.py "Add automatically|Add to home screen" > /tmp/xy; adb shell input tap $(cat /tmp/xy); sleep 14; adb shell input keyevent HOME; sleep 3; adb exec-out screencap -p > out/home.png
adb logcat -d | grep -i "FATAL\|AndroidRuntime\|E Kora247" | tail -60 > out/log2.txt
