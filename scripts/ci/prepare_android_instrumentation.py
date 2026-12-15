#!/usr/bin/env python3
"""Migrate only the instrumentation harness in the verified 2.8.0 CI checkout."""

import hashlib
import sys
from pathlib import Path


BASE_SHA256 = {
    "app/build.gradle": "f3e078e03570ba5b1b78f2285450e476fdbf744e1fcf7c3b174007f27f9525d8",
    "gradle.properties": "0802e6b00117bc4c5fe3133050a5b4541971236b177b4d982df120bc3a1becdd",
    "app/src/androidTest/java/com/adelvis/fitai/AppLaunchTest.java":
        "808ee402267baffeb336f4982fa26c2dfb9ef3259b465cf9882a122622b85c1a",
}
TEST_PATH = "app/src/androidTest/java/com/adelvis/fitai/AppLaunchTest.java"


def replace_once(value: str, old: str, new: str) -> str:
    if value.count(old) != 1:
        raise ValueError("Unexpected historical instrumentation configuration")
    return value.replace(old, new, 1)


def apply(project: Path, test_overlay: Path) -> None:
    originals = {relative: (project / relative).read_bytes() for relative in BASE_SHA256}
    for relative, content in originals.items():
        if hashlib.sha256(content).hexdigest() != BASE_SHA256[relative]:
            raise ValueError(f"Historical source differs from the verified archive: {relative}")

    gradle = replace_once(
        originals["app/build.gradle"].decode(),
        'testInstrumentationRunner "android.test.InstrumentationTestRunner"',
        'testInstrumentationRunner "androidx.test.runner.AndroidJUnitRunner"',
    )
    gradle = replace_once(
        gradle,
        "dependencies {\n",
        "dependencies {\n"
        "    androidTestImplementation 'androidx.test:core:1.7.0'\n"
        "    androidTestImplementation 'androidx.test:runner:1.7.0'\n"
        "    androidTestImplementation 'androidx.test.ext:junit:1.3.0'\n",
    )
    properties = replace_once(
        originals["gradle.properties"].decode(), "android.useAndroidX=false", "android.useAndroidX=true"
    )
    replacement = test_overlay.read_bytes()
    (project / "app/build.gradle").write_bytes(gradle.encode())
    (project / "gradle.properties").write_bytes(properties.encode())
    (project / TEST_PATH).write_bytes(replacement)
    print("AndroidX test compatibility overlay applied to verified 2.8.0 source.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: prepare_android_instrumentation.py PROJECT APP_LAUNCH_TEST_FILE")
    apply(Path(sys.argv[1]), Path(sys.argv[2]))
