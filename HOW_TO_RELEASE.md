# How to Create Your First Release

Since the automated build system is now set up, here's how to create the v1.0.0 release with the .exe file.

## Quick Method: Manual GitHub Actions Trigger

This is the **easiest** way to create the release right now:

### Steps:

1. **Go to your repository on GitHub**
   - Visit: https://github.com/rum477/Bandicam-clone

2. **Navigate to Actions tab**
   - Click on "Actions" in the top menu

3. **Select the workflow**
   - Click on "Build and Release Desktop Recorder" in the left sidebar

4. **Run the workflow**
   - Click the "Run workflow" button (top right)
   - A dropdown will appear
   - Enter version: `v1.0.0`
   - Click the green "Run workflow" button

5. **Wait for build to complete**
   - The build will start automatically
   - Takes about 3-5 minutes
   - You'll see a green checkmark when done

6. **Check your release**
   - Go to the "Releases" section of your repository
   - You should see "Desktop Recorder v1.0.0"
   - Download `DesktopRecorder.exe` to test!

## Alternative Method: Using Tags (After Merging)

If you prefer to use tags:

### After merging the PR to main:

1. **Pull the latest code**
   ```bash
   git checkout main
   git pull
   ```

2. **Use the release script**

   On Linux/Mac:
   ```bash
   ./create-release.sh v1.0.0
   ```

   On Windows:
   ```bash
   create-release.bat v1.0.0
   ```

3. **The script will:**
   - Create the git tag
   - Push it to GitHub
   - Trigger the automated build
   - Create the release

## What Happens During the Build

The GitHub Actions workflow will:

1. ✅ Set up a Windows Server environment
2. ✅ Install Python 3.10 and all dependencies
3. ✅ Build the executable using PyInstaller
4. ✅ Verify the build succeeded
5. ✅ Create a release package (ZIP)
6. ✅ Publish the GitHub release
7. ✅ Upload DesktopRecorder.exe
8. ✅ Upload DesktopRecorder-Windows.zip
9. ✅ Generate release notes

Build output:
- **DesktopRecorder.exe** (~80-150MB standalone executable)
- **DesktopRecorder-Windows.zip** (package with docs)

## Monitoring the Build

While the build is running:

1. Go to Actions tab
2. Click on the running workflow
3. Watch the progress in real-time
4. See the build logs

If anything fails, the logs will show exactly what went wrong.

## After Release is Created

Once complete:

1. **Download the .exe**
   - Go to Releases section
   - Download DesktopRecorder.exe

2. **Test it**
   - Run the executable
   - Record a test video
   - Verify audio and video work

3. **Share it**
   - The release URL: https://github.com/rum477/Bandicam-clone/releases/tag/v1.0.0
   - Direct download: https://github.com/rum477/Bandicam-clone/releases/download/v1.0.0/DesktopRecorder.exe

## Creating Future Releases

For v1.1.0, v1.2.0, etc.:

**Option 1: GitHub Web Interface**
- Actions → Run workflow → Enter version

**Option 2: Release Script** (from main branch)
```bash
./create-release.sh v1.1.0
```

**Option 3: Manual Tag**
```bash
git tag -a v1.1.0 -m "Release v1.1.0"
git push origin v1.1.0
```

All three methods trigger the same automated build!

## Troubleshooting

### Build Fails

- Check the Actions logs for errors
- Verify requirements.txt has all dependencies
- Ensure DesktopRecorder.spec is correct

### Release Not Created

- Check if GITHUB_TOKEN has permissions
- Verify Actions are enabled in repository settings
- Check for workflow syntax errors

### Can't Download .exe

- Wait for build to complete (check Actions tab)
- Refresh the Releases page
- Check if build succeeded (green checkmark)

## Need Help?

If something doesn't work:
1. Check the Actions logs
2. Review this guide
3. See RELEASE.md for detailed info
4. Open an issue if needed

---

**Ready to create your first release?** Follow the Quick Method above! 🚀
