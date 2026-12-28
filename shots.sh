mkdir -p out; adb install -r build/outputs/apk/debug/*.apk
adb shell am start -n online.kora247.app/.WidgetPreview; sleep 14; adb exec-out screencap -p > out/widget.png
adb shell "echo 'chrome --disable-fre --no-default-browser-check --no-first-run --disable-digital-asset-link-verification-for-url=https://kora247.online' > /data/local/tmp/chrome-command-line"
adb shell am set-debug-app --persistent com.android.chrome
adb shell am start -n online.kora247.app/.MainActivity; sleep 3; adb exec-out screencap -p > out/start.png; sleep 25; adb exec-out screencap -p > out/app.png
adb logcat -d | grep -i "kora247\|AndroidRuntime" | tail -80 > out/log.txt
