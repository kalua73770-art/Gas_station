# Gas Station Simulator — Cloud Android Build

This repository has a GitHub Actions workflow at `.github/workflows/android-debug.yml`.

## Add the project source archive

Upload the prepared `GasStationCloudBundle.zip` file to the repository root (GitHub → Add file → Upload files). The workflow extracts the archive, locates `project.godot`, imports it with Godot 4.3, runs the landscape/parser regression tests, and attempts to export an ARM64 Android Debug APK.

## Get the APK

After the upload commit, open the repository's **Actions** tab, select **Android Debug APK**, open the latest successful run, and download the artifact named `GasStation-Android-Debug-APK`.

The artifact is a debug APK for device testing, not a Play Store release. Runtime gameplay, touch controls, NPC navigation, collisions, and actual device FPS still need testing on a physical Android phone.

## Project

The prepared project is Godot 4.x, landscape 16:9, GL Compatibility renderer, package ID `com.ajmat.gasstation`.
