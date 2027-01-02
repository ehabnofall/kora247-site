mkdir -p out; S(){ adb exec-out screencap -p > out/$1.png; }
adb logcat -G 8M; adb install -r build/outputs/apk/debug/*.apk; adb shell pm grant online.kora247.app android.permission.POST_NOTIFICATIONS
adb shell am start -n online.kora247.app/.VoiceList; for i in $(seq 25); do sleep 8; adb logcat -d | grep -q 'vl END' && break; done; mkdir -p out/voices; for f in $(adb shell run-as online.kora247.app ls files | tr -d '\r' | grep '^v_'); do adb exec-out run-as online.kora247.app cat files/$f > out/voices/$f; done
adb logcat -d | grep "vl " > out/voices.txt
