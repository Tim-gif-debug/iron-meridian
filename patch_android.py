#!/usr/bin/env python3
"""Set up the freshly created Capacitor Android project for Iron Meridian.

Usage: python3 android-setup/patch_android.py <version name> <build number>
Run it after `npx cap add android` and before `npx cap sync android`. It can be run twice without harm.

What it does:
- landscape only (either way up), kept through rotation
- full screen: the status and navigation bars are hidden and come back with a swipe; the screen stays on while the game is open
- draws into the camera cut-out area on the short edges, so the game's own safe-area padding decides where buttons go
- sets the version name and build number
- no Play Store upload is set up here; the project only has to build
"""
import re, sys, pathlib

ver = sys.argv[1] if len(sys.argv) > 1 else '1.3.1'
build = sys.argv[2] if len(sys.argv) > 2 else '14'
root = pathlib.Path(__file__).resolve().parent.parent / 'android'
if not root.exists():
    sys.exit('android/ not found: run `npx cap add android` first')

# manifest: landscape, and keep the configuration changes the web view handles itself
mf = root / 'app/src/main/AndroidManifest.xml'
s = mf.read_text()
if 'android:screenOrientation' not in s:
    s = s.replace('android:name=".MainActivity"', 'android:name=".MainActivity"\n            android:screenOrientation="sensorLandscape"', 1)
mf.write_text(s)

# theme: no title bar, black behind the web view, and use the cut-out area on the short edges
st = root / 'app/src/main/res/values/styles.xml'
s = st.read_text()
if 'windowLayoutInDisplayCutoutMode' not in s:
    s = s.replace('<item name="android:background">@null</item>', '<item name="android:background">@null</item>\n        <item name="android:windowFullscreen">true</item>\n        <item name="android:windowLayoutInDisplayCutoutMode" tools:targetApi="p">shortEdges</item>', 1)
    if 'xmlns:tools' not in s:
        s = s.replace('<resources>', '<resources xmlns:tools="http://schemas.android.com/tools">', 1)
st.write_text(s)

# activity: immersive mode (bars hidden, swipe to show), screen kept on
act = next((root / 'app/src/main/java').rglob('MainActivity.java'))
pkg = re.search(r'package\s+([\w.]+);', act.read_text()).group(1)
act.write_text(f'''package {pkg};

import android.os.Bundle;
import android.view.WindowManager;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;

// Iron Meridian: landscape, full screen, screen kept on. The back button is handled in the web game (pause, back one menu, ask before leaving).
public class MainActivity extends BridgeActivity {{
    @Override
    public void onCreate(Bundle savedInstanceState) {{
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        hideBars();
    }}

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {{
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) hideBars();
    }}

    private void hideBars() {{
        WindowCompat.setDecorFitsSystemWindows(getWindow(), false);
        WindowInsetsControllerCompat c = WindowCompat.getInsetsController(getWindow(), getWindow().getDecorView());
        c.hide(WindowInsetsCompat.Type.systemBars());
        c.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
    }}
}}
''')

# version name and build number
bg = root / 'app/build.gradle'
s = bg.read_text()
s = re.sub(r'versionCode\s+\d+', f'versionCode {int(build)}', s, count=1)
s = re.sub(r'versionName\s+"[^"]*"', f'versionName "{ver}"', s, count=1)
bg.write_text(s)
print(f'android project patched: version {ver} ({build}), landscape, full screen, cut-out short edges')
