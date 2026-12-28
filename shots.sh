mkdir -p out; adb install -r build/outputs/apk/debug/*.apk
adb shell am start -n online.kora247.app/.WidgetPreview; sleep 14; adb exec-out screencap -p > out/widget.png
adb shell "echo 'chrome --disable-fre --no-default-browser-check --no-first-run --disable-digital-asset-link-verification-for-url=https://kora247.online' > /data/local/tmp/chrome-command-line"
adb shell am set-debug-app --persistent com.android.chrome
adb shell am start -n online.kora247.app/.MainActivity; sleep 3; adb exec-out screencap -p > out/start.png; sleep 25; adb exec-out screencap -p > out/app.png
adb logcat -d | grep -i "kora247\|AndroidRuntime" | tail -80 > out/log.txt
# the real (shrunk) build: opens, and its widget lands on the home screen
adb uninstall online.kora247.app; AS=$(ls -d $ANDROID_HOME/build-tools/3*/apksigner | tail -1)
cp out/kora247-unsigned.apk /tmp/r.apk; $AS sign --ks ~/.android/debug.keystore --ks-pass pass:android /tmp/r.apk; adb install /tmp/r.apk; adb logcat -c
adb shell am start -n online.kora247.app/.MainActivity; sleep 15; adb exec-out screencap -p > out/release.png
adb root; sleep 4; adb shell input keyevent HOME; adb shell am start -n online.kora247.app/.AddWidgetActivity; sleep 5
adb shell uiautomator dump /sdcard/u.xml; adb pull /sdcard/u.xml /tmp/u.xml; XY=$(python3 -c "
import re;s=open('/tmp/u.xml').read();m=re.search(r'text=\"Add (?:automatically|to home screen)\"[^>]*bounds=\"\[(\d+),(\d+)\]\[(\d+),(\d+)\]',s,re.I);a=list(map(int,m.groups()));print((a[0]+a[2])//2,(a[1]+a[3])//2)"); adb shell input tap $XY; sleep 12; adb shell input keyevent HOME; sleep 3; adb exec-out screencap -p > out/home.png
adb logcat -d | grep -i "kora247\|AndroidRuntime" | grep -i "exception\|FATAL\|at \|E Kora" | tail -60 > out/log2.txt
