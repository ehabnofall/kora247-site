mkdir -p out; adb install -r build/outputs/apk/debug/*.apk
adb shell pm grant online.kora247.app android.permission.POST_NOTIFICATIONS
adb shell am start -n online.kora247.app/.WidgetPreview; sleep 14; adb exec-out screencap -p > out/widget.png; adb shell dumpsys notification --noredact | grep -A12 'pkg=online.kora247\|online.kora247.app' | head -60 > out/notif.txt; adb logcat -d | grep 'Kora247\|NotificationService' | tail -30 >> out/notif.txt; adb shell run-as online.kora247.app cat shared_prefs/k.xml >> out/notif.txt; adb shell cmd statusbar expand-notifications; sleep 3; adb exec-out screencap -p > out/notif.png; adb shell cmd statusbar collapse
adb shell locksettings set-pin 1111; adb shell input keyevent 26; sleep 2; adb shell input keyevent 26; sleep 3; adb exec-out screencap -p > out/lock.png; adb shell locksettings clear --old 1111; adb shell wm dismiss-keyguard; sleep 2; adb shell input keyevent 82; sleep 1
adb shell "echo 'chrome --disable-fre --no-default-browser-check --no-first-run --disable-digital-asset-link-verification-for-url=https://kora247.online' > /data/local/tmp/chrome-command-line"
adb shell am set-debug-app --persistent com.android.chrome
adb shell am start -n online.kora247.app/.MainActivity; sleep 3; adb exec-out screencap -p > out/start.png; sleep 25; adb exec-out screencap -p > out/app.png
adb shell pm clear online.kora247.app >/dev/null; adb shell am start -n online.kora247.app/.MainActivity; sleep 18; tap(){ adb shell uiautomator dump /sdcard/u.xml >/dev/null; adb pull /sdcard/u.xml /tmp/u.xml >/dev/null; cp /tmp/u.xml out/u.xml; XY=$(python3 find.py "$1"); for z in 1 2 3 4 5 6; do [ -n "$XY" ] && break; sleep 4; adb shell uiautomator dump /sdcard/u.xml >/dev/null; adb pull /sdcard/u.xml /tmp/u.xml >/dev/null; XY=$(python3 find.py "$1"); done; echo "tap $1 $XY" >> out/taps.txt; adb shell input tap $XY; sleep ${2:-2}; }
tap 'الأهلي'; tap 'المصري'; adb exec-out screencap -p > out/pick.png; tap 'يلا بينا' 7; adb exec-out screencap -p > out/team.png; adb shell dumpsys package online.kora247.app | grep POST_NOTIF >> out/taps.txt; tap 'Allow' 4; adb exec-out screencap -p > out/perm2.png; tap 'Allow' 4; tap 'Allow' 25; adb exec-out screencap -p > out/team2.png; adb shell run-as online.kora247.app cat shared_prefs/k.xml >> out/taps.txt
adb logcat -c; sleep 5; adb shell dumpsys notification --noredact | grep -A3 'NotificationRecord' | head -40 > out/push.txt; adb logcat -d | grep -i 'cr_\|TWA\|kora\|GCM\|FCM\|firebase\|notif' | tail -120 >> out/push.txt; adb shell cmd statusbar expand-notifications; sleep 3; adb exec-out screencap -p > out/push.png; adb shell cmd statusbar collapse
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
