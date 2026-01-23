# Release Process

This document explains how to create a new release of Desktop Recorder.

## Automated Release (Recommended)

The project uses GitHub Actions to automatically build the Windows executable and create releases.

### Creating a Release

#### Method 1: Using the Release Script

**On Linux/Mac:**
```bash
./create-release.sh v1.0.0
```

**On Windows:**
```batch
create-release.bat v1.0.0
```

The script will:
1. Create a git tag with the version
2. Push the tag to GitHub
3. Trigger the GitHub Actions workflow
4. Build the executable on Windows
5. Create a GitHub release with the .exe

#### Method 2: Manual Tag Creation

```bash
# Create annotated tag
git tag -a v1.0.0 -m "Release v1.0.0"

# Push tag to GitHub
git push origin v1.0.0
```

This triggers the same automated build process.

#### Method 3: Manual Workflow Trigger

1. Go to your GitHub repository
2. Click "Actions" tab
3. Select "Build and Release Desktop Recorder" workflow
4. Click "Run workflow"
5. Enter version (e.g., v1.0.0)
6. Click "Run workflow"

### What Happens During Build

The GitHub Actions workflow:

1. **Sets up Windows environment**
   - Uses Windows Server (latest)
   - Installs Python 3.10
   - Installs all dependencies

2. **Builds the executable**
   - Runs PyInstaller
   - Creates single-file .exe
   - Verifies build succeeded

3. **Creates release package**
   - Packages .exe with documentation
   - Creates ZIP file for distribution

4. **Publishes release**
   - Creates GitHub release
   - Uploads executable
   - Uploads ZIP package
   - Generates release notes

Build time: ~3-5 minutes

## Manual Release (Advanced)

If you need to build manually on a Windows machine:

### Prerequisites

- Windows 10 or later
- Python 3.8+
- Git

### Steps

1. **Clone repository**
   ```bash
   git clone https://github.com/yourusername/Bandicam-clone.git
   cd Bandicam-clone
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Build executable**
   ```bash
   python build_exe.py
   ```
   Or:
   ```bash
   pyinstaller --onefile --windowed --name=DesktopRecorder recorder.py
   ```

4. **Test the executable**
   ```bash
   dist\DesktopRecorder.exe
   ```

5. **Create release on GitHub**
   - Go to repository → Releases → Draft a new release
   - Create a new tag (e.g., v1.0.0)
   - Upload `dist/DesktopRecorder.exe`
   - Add release notes
   - Publish release

## Version Numbering

Follow [Semantic Versioning](https://semver.org/):

- **v1.0.0** - Major release (breaking changes)
- **v1.1.0** - Minor release (new features, backward compatible)
- **v1.1.1** - Patch release (bug fixes)

### Examples

- **v1.0.0** - Initial release
- **v1.1.0** - Added pause/resume feature
- **v1.1.1** - Fixed audio sync issue
- **v2.0.0** - Redesigned UI (breaking change)

## Release Checklist

Before creating a release:

- [ ] All features working as expected
- [ ] Code committed and pushed to main branch
- [ ] Tests passing (if applicable)
- [ ] Documentation updated
- [ ] README.md reflects current features
- [ ] Version number decided
- [ ] CHANGELOG updated (if you maintain one)

After creating release:

- [ ] Verify GitHub Actions completed successfully
- [ ] Download and test the released .exe
- [ ] Verify release notes are correct
- [ ] Test on clean Windows installation
- [ ] Announce release (if applicable)

## Troubleshooting Build Issues

### Build Fails in GitHub Actions

**Check the Actions log:**
1. Go to repository → Actions
2. Click on the failed workflow run
3. Expand failed steps to see errors

**Common issues:**

- **Missing dependencies**: Check requirements.txt
- **PyInstaller errors**: Check DesktopRecorder.spec
- **Import errors**: Add missing modules to hiddenimports

### Release Not Created

**Possible causes:**

- No GITHUB_TOKEN permission (check repository settings)
- Tag already exists (delete and recreate)
- Workflow file has syntax errors

**Solution:**
- Check Actions log for specific errors
- Verify workflow file syntax
- Ensure repository has Actions enabled

### Executable Not Working

**If built .exe has issues:**

1. Test locally first (build manually on Windows)
2. Check PyInstaller version compatibility
3. Verify all dependencies are included
4. Check for antivirus interference

## Release Artifacts

Each release includes:

1. **DesktopRecorder.exe** - Standalone executable
   - Size: ~80-150MB
   - No installation required
   - Includes all dependencies

2. **DesktopRecorder-Windows.zip** - Complete package
   - Contains executable
   - README.md
   - USAGE.md
   - LICENSE

3. **Source code** - Automatic GitHub archives
   - .zip and .tar.gz formats
   - Full source code at tagged version

## Updating a Release

To update an existing release:

1. **Delete the release** (keep the tag)
2. **Delete the tag**:
   ```bash
   git tag -d v1.0.0
   git push origin :refs/tags/v1.0.0
   ```
3. **Create new tag** with same version
4. **Trigger build** again

Or create a new patch version (e.g., v1.0.1).

## Pre-releases

For beta/RC versions:

1. Use pre-release tag: `v1.0.0-beta.1`, `v1.0.0-rc.1`
2. Mark as pre-release in GitHub
3. Add warning in release notes

## Hotfix Releases

For urgent bug fixes:

1. Create patch version (e.g., v1.0.1)
2. Add "Hotfix" label in release notes
3. List specific bugs fixed
4. Deploy quickly

## Multi-Platform Builds (Future)

Currently Windows-only. For future multi-platform:

- Use matrix builds in GitHub Actions
- Build on Windows, Linux, macOS
- Create platform-specific packages
- Use appropriate packaging (exe, AppImage, dmg)

## CI/CD Best Practices

- Keep builds fast (currently ~3-5 minutes)
- Cache dependencies when possible
- Run tests before building (when added)
- Use semantic versioning
- Automate release notes generation
- Sign executables (future enhancement)

## Getting Help

If you encounter issues with releases:

1. Check this document
2. Review GitHub Actions logs
3. Check BUILD_INSTRUCTIONS.md
4. Open an issue on GitHub

---

**Happy releasing! 🚀**
