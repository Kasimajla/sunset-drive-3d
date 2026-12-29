import base64
import glob
import os
from PIL import Image, ImageDraw

# ===== إعدادات التحديثات المستقبلية =====
# عند كل تحديث جديد للعبة، ارفع VERSION_CODE بمقدار 1 (مثلاً 2 ثم 3)
APP_NAME = "Sunset Drive 3D"
APPLICATION_ID = "com.qasoum.sunsetdrive3d"
VERSION_CODE = 1
VERSION_NAME = "1.0.0"

KEYSTORE_B64 = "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"

def write(path, content):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)

# 1. Find HTML game file in repository root
html_candidates = [f for f in sorted(glob.glob("*.html")) if f.lower() != "index.html"]
if os.path.exists("index.html"):
    html_src = "index.html"
elif html_candidates:
    html_src = html_candidates[0]
else:
    raise FileNotFoundError("No .html game file found in repository root!")

print("Using HTML game file:", html_src)
with open(html_src, "r", encoding="utf-8") as f:
    html_content = f.read()

old_script = '<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>'
if old_script in html_content:
    html_content = html_content.replace(old_script, '<script src="./three.min.js"></script>', 1)

write("app/src/main/assets/index.html", html_content)

# 2. Decode fixed signing keystore (keeps updates compatible forever)
os.makedirs("app", exist_ok=True)
with open("app/sunsetdrive-fixed.keystore", "wb") as f:
    f.write(base64.b64decode(KEYSTORE_B64))

# 3. Generate all Android launcher icons from icon PNG
png_candidates = sorted(glob.glob("*.png"))
if not png_candidates:
    raise FileNotFoundError("No .png icon file found in repository root!")
icon_src = png_candidates[0]
print("Using icon image:", icon_src)

img = Image.open(icon_src).convert("RGBA")
densities = {
    "mipmap-mdpi": 48,
    "mipmap-hdpi": 72,
    "mipmap-xhdpi": 96,
    "mipmap-xxhdpi": 144,
    "mipmap-xxxhdpi": 192,
}

for folder, size in densities.items():
    out_folder = os.path.join("app/src/main/res", folder)
    os.makedirs(out_folder, exist_ok=True)
    resized = img.resize((size, size), Image.Resampling.LANCZOS)
    resized.save(os.path.join(out_folder, "ic_launcher.png"), "PNG")

    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, size - 1, size - 1), fill=255)
    round_img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    round_img.paste(resized, (0, 0), mask)
    round_img.save(os.path.join(out_folder, "ic_launcher_round.png"), "PNG")

os.makedirs("app/src/main/res/drawable-nodpi", exist_ok=True)
fg_canvas = Image.new("RGBA", (432, 432), (0, 0, 0, 0))
fg_inner = img.resize((312, 312), Image.Resampling.LANCZOS)
fg_canvas.paste(fg_inner, ((432 - 312) // 2, (432 - 312) // 2), fg_inner)
fg_canvas.save("app/src/main/res/drawable-nodpi/ic_launcher_foreground.png", "PNG")

adaptive_xml = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background" />
    <foreground android:drawable="@drawable/ic_launcher_foreground" />
</adaptive-icon>
"""
write("app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml", adaptive_xml)
write("app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml", adaptive_xml)

# 4. Android XML resources
write("app/src/main/res/values/strings.xml", f"""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">{APP_NAME}</string>
</resources>
""")

write("app/src/main/res/values/colors.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">#000000</color>
    <color name="game_background">#120B14</color>
</resources>
""")

write("app/src/main/res/values/themes.xml", """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.SunsetDrive3D" parent="Theme.AppCompat.NoActionBar">
        <item name="android:windowBackground">@color/game_background</item>
        <item name="android:colorBackground">@color/game_background</item>
        <item name="android:windowFullscreen">true</item>
        <item name="android:statusBarColor">@android:color/transparent</item>
        <item name="android:navigationBarColor">@android:color/transparent</item>
    </style>
</resources>
""")

# 5. AndroidManifest.xml
write("app/src/main/AndroidManifest.xml", """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />

    <application
        android:allowBackup="true"
        android:hardwareAccelerated="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/Theme.SunsetDrive3D">

        <activity
            android:name=".MainActivity"
            android:configChanges="orientation|screenSize|screenLayout|smallestScreenSize|keyboardHidden|keyboard|navigation"
            android:exported="true"
            android:hardwareAccelerated="true"
            android:launchMode="singleTask"
            android:screenOrientation="sensorLandscape">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

    </application>
</manifest>
""")

# 6. MainActivity.kt
write("app/src/main/java/com/qasoum/sunsetdrive3d/MainActivity.kt", """package com.qasoum.sunsetdrive3d

import android.annotation.SuppressLint
import android.graphics.Color
import android.os.Build
import android.os.Bundle
import android.view.View
import android.view.WindowManager
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebResourceResponse
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Toast
import androidx.activity.OnBackPressedCallback
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.WindowCompat
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.WindowInsetsControllerCompat
import androidx.webkit.WebViewAssetLoader

class MainActivity : AppCompatActivity() {

    private lateinit var webView: WebView
    private var lastBackPressTime = 0L

    @SuppressLint("SetJavaScriptEnabled")
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        setupFullscreen()

        val assetLoader = WebViewAssetLoader.Builder()
            .addPathHandler("/assets/", WebViewAssetLoader.AssetsPathHandler(this))
            .build()

        webView = WebView(this).apply {
            setBackgroundColor(Color.parseColor("#120B14"))
            setLayerType(View.LAYER_TYPE_HARDWARE, null)
            isVerticalScrollBarEnabled = false
            isHorizontalScrollBarEnabled = false
            overScrollMode = View.OVER_SCROLL_NEVER

            settings.apply {
                javaScriptEnabled = true
                domStorageEnabled = true
                databaseEnabled = true
                mediaPlaybackRequiresUserGesture = false
                useWideViewPort = true
                loadWithOverviewMode = true
                cacheMode = WebSettings.LOAD_DEFAULT
                builtInZoomControls = false
                displayZoomControls = false
                setSupportZoom(false)
            }

            webChromeClient = WebChromeClient()
            webViewClient = object : WebViewClient() {
                override fun shouldInterceptRequest(
                    view: WebView,
                    request: WebResourceRequest
                ): WebResourceResponse? {
                    return assetLoader.shouldInterceptRequest(request.url)
                }
            }
        }

        setContentView(webView)
        webView.loadUrl("https://appassets.androidplatform.net/assets/index.html")

        onBackPressedDispatcher.addCallback(this, object : OnBackPressedCallback(true) {
            override fun handleOnBackPressed() {
                val now = System.currentTimeMillis()
                if (now - lastBackPressTime < 2000L) {
                    finish()
                } else {
                    lastBackPressTime = now
                    Toast.makeText(
                        this@MainActivity,
                        "اضغط مرة أخرى للخروج من اللعبة",
                        Toast.LENGTH_SHORT
                    ).show()
                }
            }
        })
    }

    private fun setupFullscreen() {
        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
        WindowCompat.setDecorFitsSystemWindows(window, false)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            window.attributes.layoutInDisplayCutoutMode =
                WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES
        }
        hideSystemBars()
    }

    private fun hideSystemBars() {
        val controller = WindowInsetsControllerCompat(window, window.decorView)
        controller.systemBarsBehavior =
            WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
        controller.hide(WindowInsetsCompat.Type.systemBars())
    }

    override fun onWindowFocusChanged(hasFocus: Boolean) {
        super.onWindowFocusChanged(hasFocus)
        if (hasFocus) {
            hideSystemBars()
        }
    }

    override fun onResume() {
        super.onResume()
        webView.onResume()
        hideSystemBars()
    }

    override fun onPause() {
        webView.onPause()
        super.onPause()
    }

    override fun onDestroy() {
        webView.destroy()
        super.onDestroy()
    }
}
""")

# 7. Gradle files
write("settings.gradle.kts", """pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}

dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}

rootProject.name = "SunsetDrive3D"
include(":app")
""")

write("build.gradle.kts", """plugins {
    id("com.android.application") version "8.7.3" apply false
    id("org.jetbrains.kotlin.android") version "2.0.21" apply false
}
""")

write("gradle.properties", """org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
kotlin.code.style=official
android.nonTransitiveRClass=true
""")

write("app/proguard-rules.pro", """-keep class com.qasoum.sunsetdrive3d.** { *; }
""")

write("app/build.gradle.kts", f"""plugins {{
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}}

android {{
    namespace = "{APPLICATION_ID}"
    compileSdk = 35

    defaultConfig {{
        applicationId = "{APPLICATION_ID}"
        minSdk = 24
        targetSdk = 35
        versionCode = {VERSION_CODE}
        versionName = "{VERSION_NAME}"
    }}

    signingConfigs {{
        create("release") {{
            storeFile = file("sunsetdrive-fixed.keystore")
            storePassword = "SunsetDrive2026!Fixed"
            keyAlias = "sunsetdrive"
            keyPassword = "SunsetDrive2026!Fixed"
        }}
    }}

    buildTypes {{
        release {{
            isMinifyEnabled = false
            isShrinkResources = false
            signingConfig = signingConfigs.getByName("release")
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }}
        debug {{
            signingConfig = signingConfigs.getByName("release")
        }}
    }}

    compileOptions {{
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }}

    kotlinOptions {{
        jvmTarget = "17"
    }}
}}

dependencies {{
    implementation("androidx.core:core-ktx:1.15.0")
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("androidx.webkit:webkit:1.12.1")
}}
""")

print("Android project generated successfully!")
