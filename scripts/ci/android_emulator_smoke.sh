#!/usr/bin/env bash
set -euo pipefail

: "${PROJECT_DIR:?missing extracted Android project}"
: "${GRADLE_CMD:?missing selected Gradle runner}"
: "${APK_RELATIVE:?missing verified debug APK path}"
: "${APP_PACKAGE:?missing verified Android package}"
cd "$PROJECT_DIR"

"$GRADLE_CMD" --stacktrace --no-daemon connectedProDebugAndroidTest
test -f "$APK_RELATIVE"
sha256sum -c FITAI_APK_SHA256.txt
adb install -r "$APK_RELATIVE"

# Resolve the actual launcher and block until that activity starts.
adb shell am force-stop "$APP_PACKAGE"
launcher="$(adb shell cmd package resolve-activity --brief \
  -a android.intent.action.MAIN -c android.intent.category.LAUNCHER -p "$APP_PACKAGE" \
  | tr -d '\r' | tail -n 1)"
if [[ "$launcher" != "$APP_PACKAGE/"?* ]]; then
  echo "::error::No launcher activity resolved for the verified package."
  exit 1
fi
launch="$(adb shell am start -W -n "$launcher" | tr -d '\r')"
printf '%s\n' "$launch"
grep -Fxq 'Status: ok' <<< "$launch"
adb shell pidof "$APP_PACKAGE"
