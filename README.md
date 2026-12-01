# TasteWiser Android foundation • 0.8
This is source, not a compiled APK. Android platform scaffolding is generated locally by Flutter. No paid account is required for a debug APK.

## Windows setup
1. Install the stable Flutter SDK: https://docs.flutter.dev/install and Android Studio: https://developer.android.com/studio . Add Flutter's bin directory to PATH, install Android SDK tools, then run `flutter doctor` and `flutter doctor --android-licenses`.
2. Extract the ZIP. Open PowerShell in the extracted project folder. Run `powershell -ExecutionPolicy Bypass -File .\build_android.ps1`.
3. The script creates the Android scaffold if missing, adds Internet permission, resolves dependencies, runs analysis/tests, and builds a debug APK. The APK is at `build/app/outputs/flutter-apk/app-debug.apk`. If analysis reports a problem, stop and fix it before building (no SDK available for validation in the authoring environment).
4. Transfer the APK to an Android phone and allow installation from the selected source if prompted. Alternatively enable USB debugging and use `flutter run`.

## Architecture
- Native Flutter home, search, recipe details, favourites and personalized planner.
- Recipe library includes eight existing site records as a fallback. Native HTTP pagination avoids browser CORS limitations; website access and every image remain unverified. Sync caches text records, not image files. Nutrition only shows source fields when available.
- Tools tab embeds the existing V7 HTML bundled locally, not the live site. Its independent cache and planner remain transitional. Native planner is separate and does not depend on JavaScript. No health data is transmitted by the native planner. The native planner uses a limited meal suggestion library, not the website's full engine. The meal targets are not actual measured nutrition; allergy filtering is not comprehensive. Native PDF export, ingredient-wise nutrition and serving scaling are pending.
- App ID generated for testing: com.tastewiser.tastewiser. Debug signing only; branding icon and release signing remain pending.

## QA checklist on phone
- Launch offline: seed recipes and local tools visible; remote photos may be unavailable.
- Connect Internet, refresh, check full pagination, image loading, recipe details and nutrition against site.
- Enter 70 kg, 175 cm, age 30, male, sedentary, maintain in native Planner. Expect 7 days, BMI 22.9, ~1979 kcal/day; invalid age rejected.
- Change dietary preference and avoid foods; inspect all meals for actual ingredients before use.
- Test saved favourites across app restart and individual tools; test PDF separately (not yet native).

No Flutter SDK or Android SDK was present in the authoring environment. Dart analysis, unit tests and APK compilation have not been executed here.

## V9: Free cloud build (no local SDK required)
1. Create a repository at https://github.com/new using a free GitHub account. Keep it private if desired; private repositories have plan-dependent Actions limits. Public repositories generally have free standard hosted runner usage. Do not upload credentials.
2. Extract the V9 ZIP. Upload all contents of the project folder to the repository root, including the hidden `.github/workflows/android.yml` file (create that path manually in GitHub if the upload omits it). Commit to `main`.
3. Open Actions > TasteWiser Android APK > Run workflow (or use the run triggered by the main-branch commit). Ensure Actions is enabled. Open the run to inspect analysis and test logs.
4. Only if the run succeeds, download the TasteWiser-Android-debug artifact, extract app-debug.apk and install it on your Android device. Debug APK is for testing only, not Play Store distribution.
5. If a step fails, share its error log. No APK is uploaded by this workflow unless analysis, tests and compilation succeed.

V9 adds build automation, not a verified Android binary. No hosted build has been executed in the current environment. Internet DNS and Flutter SDK were unavailable here.
