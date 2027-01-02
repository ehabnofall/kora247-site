mkdir -p out; S(){ adb exec-out screencap -p > out/$1.png; }
adb logcat -G 8M; adb install -r build/outputs/apk/debug/*.apk; adb shell pm grant online.kora247.app android.permission.POST_NOTIFICATIONS

adb shell am start -n online.kora247.app/.EnPreview --es l en; for i in $(seq 14); do sleep 8; adb logcat -d | grep -q 'en END' && break; done; S en-heads; adb logcat -d | grep "Kora247 :" > out/english.txt; adb logcat -c; adb shell am start -n online.kora247.app/.EnPreview --es l en --es v basel; for i in $(seq 14); do sleep 8; adb logcat -d | grep -q "en END" && break; done
adb shell input keyevent HOME; adb shell cmd statusbar expand-notifications; sleep 3; S en-shade; adb shell cmd statusbar collapse
adb shell am start -n online.kora247.app/.WidgetPreview; sleep 22; S en-widget; adb shell cmd statusbar expand-notifications; sleep 3; S en-lock; adb shell cmd statusbar collapse
adb shell pm clear online.kora247.app; adb shell pm grant online.kora247.app android.permission.POST_NOTIFICATIONS; adb shell am start -n online.kora247.app/.MainActivity; sleep 14; adb shell input tap 540 275; sleep 6; S app-en; adb shell input tap 900 1260; sleep 2; adb shell input tap 540 2120; sleep 8; adb shell run-as online.kora247.app cat shared_prefs/k.xml > out/prefs.txt
adb shell am start -a android.intent.action.VIEW -d 'https://kora247.online/m/?a=3#alerts' -n online.kora247.app/.MainActivity; sleep 5; adb shell input swipe 540 1900 540 500 300; sleep 2; S app-alerts
adb shell dumpsys notification --noredact | grep "NotificationChannel{mId='" | grep -o "mId='[a-z0-9]*', mName=[^,]*" | sort -u > out/channels.txt
adb shell pm clear online.kora247.app; adb shell pm grant online.kora247.app android.permission.POST_NOTIFICATIONS; adb shell am start -n online.kora247.app/.EnPreview --es l ar --es v basel; sleep 45; adb shell cmd statusbar expand-notifications; sleep 3; S ar-shade; adb shell cmd statusbar collapse
adb logcat -d | grep -i "kora247\|AndroidRuntime" | grep -v " vl " | grep "Kora247 :\|AndroidRuntime" | tail -150 > out/log.txt
