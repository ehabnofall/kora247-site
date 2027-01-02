mkdir -p out; S(){ adb exec-out screencap -p > out/$1.png; }
p(){ adb shell input tap $1 $2; sleep ${3:-6}; }
adb install -r build/outputs/apk/debug/*.apk; adb shell pm grant online.kora247.app android.permission.POST_NOTIFICATIONS
adb shell am start -n online.kora247.app/.MainActivity; sleep 14; S 1first
p 540 275; S 2first-en; p 540 275; S 3first-ar
p 850 1000 1; p 540 2200 7; S 4team
adb shell input keyevent BACK; sleep 1; adb shell am start -n online.kora247.app/.MainActivity; sleep 5; S 4b
p 126 265; S 5team-en; p 954 265; S 6team-ar; p 126 265; S 7team-en2; p 540 2270; S 8news-en; p 954 265; S 9news-ar
adb logcat -d | grep -i "kora247\|chromium" | tail -60 > out/log.txt; adb shell dumpsys webviewupdate | head -8 >> out/log.txt
