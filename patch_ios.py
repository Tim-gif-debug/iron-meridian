#!/usr/bin/env python3
"""Adjusts the Capacitor-generated iOS project for a landscape, full-screen game.
Run from the repository root after `npx cap add ios`:  python3 ios-setup/patch_ios.py <version> <build>"""
import plistlib, re, shutil, sys, os

APP = 'ios/App/App' if len(sys.argv) < 4 else sys.argv[3]
VERSION = sys.argv[1] if len(sys.argv) > 1 else '1.3.1'
BUILD = sys.argv[2] if len(sys.argv) > 2 else '14'
ok = lambda m: print('  ok   ' + m)
skip = lambda m: print('  SKIP ' + m)

# --- Info.plist: landscape only, full screen, no status bar, controller and motion declarations
p = os.path.join(APP, 'Info.plist')
with open(p, 'rb') as f: info = plistlib.load(f)
land = ['UIInterfaceOrientationLandscapeLeft', 'UIInterfaceOrientationLandscapeRight']
info['UISupportedInterfaceOrientations'] = land
info['UISupportedInterfaceOrientations~ipad'] = land
info['UIRequiresFullScreen'] = True
info['UIStatusBarHidden'] = True
info['UIViewControllerBasedStatusBarAppearance'] = True
info['ITSAppUsesNonExemptEncryption'] = False
info['LSApplicationCategoryType'] = 'public.app-category.action-games'
info['CFBundleDisplayName'] = 'Iron Meridian'
info['UIRequiredDeviceCapabilities'] = ['arm64']
info['CADisableMinimumFrameDurationOnPhone'] = True          # lets the display run above 60 Hz where the web view allows it
info['GCSupportsControllerUserInteraction'] = True
info['GCSupportedGameControllers'] = [{'ProfileName': 'ExtendedGamepad'}]
info['NSMotionUsageDescription'] = 'Motion is used for optional gyro aiming while you look through a scope.'
with open(p, 'wb') as f: plistlib.dump(info, f)
ok('Info.plist')

# --- View controller: hide the home bar and stop edge swipes from interrupting play
sb = os.path.join(APP, 'Base.lproj', 'Main.storyboard')
ad = os.path.join(APP, 'AppDelegate.swift')
s = open(sb).read(); old = 'customClass="CAPBridgeViewController" customModule="Capacitor"'
a = open(ad).read()
if old in s and 'import Capacitor' in a:
    if 'class GameViewController' not in a:
        a += '''
// Full-screen game presentation: the home indicator fades out and screen-edge system gestures need a second swipe.
class GameViewController: CAPBridgeViewController {
    override var prefersHomeIndicatorAutoHidden: Bool { return true }
    override var preferredScreenEdgesDeferringSystemGestures: UIRectEdge { return .all }
    override var prefersStatusBarHidden: Bool { return true }
    override var supportedInterfaceOrientations: UIInterfaceOrientationMask { return .landscape }
}
'''
        open(ad, 'w').write(a)
    open(sb, 'w').write(s.replace(old, 'customClass="GameViewController" customModule="App" customModuleProvider="target"'))
    ok('GameViewController')
elif 'GameViewController' in s: ok('GameViewController (already applied)')
else: skip('storyboard layout changed, keeping the stock view controller')

# --- Launch screen: black background so there is no white flash before the loading screen
ls = os.path.join(APP, 'Base.lproj', 'LaunchScreen.storyboard')
if os.path.exists(ls):
    t = open(ls).read(); t2 = t.replace('<color key="backgroundColor" systemColor="systemBackgroundColor"/>', '<color key="backgroundColor" red="0.027" green="0.035" blue="0.027" alpha="1" colorSpace="custom" customColorSpace="sRGB"/>')
    open(ls, 'w').write(t2); ok('launch screen background' if t != t2 else 'launch screen (unchanged)')

# --- Icon and splash art
icons = os.path.join(APP, 'Assets.xcassets', 'AppIcon.appiconset'); splash = os.path.join(APP, 'Assets.xcassets', 'Splash.imageset')
if os.path.exists(os.path.join(icons, 'AppIcon-512@2x.png')): shutil.copy('resources/icon.png', os.path.join(icons, 'AppIcon-512@2x.png')); ok('app icon')
else: skip('icon set layout changed')
n = 0
if os.path.isdir(splash):
    for f in os.listdir(splash):
        if f.endswith('.png'): shutil.copy('resources/splash.png', os.path.join(splash, f)); n += 1
ok('splash images: %d' % n) if n else skip('splash set layout changed')

# --- Project settings: version, build number, iPhone only
pb = os.path.join(os.path.dirname(APP), 'App.xcodeproj', 'project.pbxproj')
t = open(pb).read()
t = re.sub(r'MARKETING_VERSION = [^;]+;', 'MARKETING_VERSION = %s;' % VERSION, t)
t = re.sub(r'CURRENT_PROJECT_VERSION = [^;]+;', 'CURRENT_PROJECT_VERSION = %s;' % BUILD, t)
t = re.sub(r'TARGETED_DEVICE_FAMILY = "[^"]+";', 'TARGETED_DEVICE_FAMILY = "1";', t)
open(pb, 'w').write(t); ok('version %s build %s, iPhone target' % (VERSION, BUILD))
