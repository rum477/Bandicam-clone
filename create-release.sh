#!/bin/bash
# Script to create a new release
# This will trigger the GitHub Actions workflow to build and release

set -e

echo "=================================================="
echo "Desktop Recorder - Create Release"
echo "=================================================="
echo

# Check if version is provided
if [ -z "$1" ]; then
    echo "Usage: ./create-release.sh <version>"
    echo "Example: ./create-release.sh v1.0.0"
    echo
    echo "This will:"
    echo "  1. Create a git tag with the version"
    echo "  2. Push the tag to GitHub"
    echo "  3. Trigger automatic build on Windows"
    echo "  4. Create a GitHub release with the .exe"
    exit 1
fi

VERSION=$1

# Validate version format
if [[ ! $VERSION =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
    echo "Error: Version must be in format v1.0.0"
    echo "Example: v1.0.0, v2.1.3, etc."
    exit 1
fi

echo "Creating release: $VERSION"
echo

# Check if tag already exists
if git rev-parse "$VERSION" >/dev/null 2>&1; then
    echo "Error: Tag $VERSION already exists"
    echo "Use a different version number or delete the existing tag:"
    echo "  git tag -d $VERSION"
    echo "  git push origin :refs/tags/$VERSION"
    exit 1
fi

# Confirm
read -p "Create release $VERSION? (y/N) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Cancelled"
    exit 1
fi

# Create annotated tag
echo "Creating git tag..."
git tag -a "$VERSION" -m "Release $VERSION"

# Push tag
echo "Pushing tag to GitHub..."
git push origin "$VERSION"

echo
echo "=================================================="
echo "Release $VERSION created successfully!"
echo "=================================================="
echo
echo "GitHub Actions is now building the executable on Windows."
echo "Check progress at:"
echo "  https://github.com/$(git config --get remote.origin.url | sed 's/.*github.com[:/]\(.*\)\.git/\1/')/actions"
echo
echo "The release will be available at:"
echo "  https://github.com/$(git config --get remote.origin.url | sed 's/.*github.com[:/]\(.*\)\.git/\1/')/releases/tag/$VERSION"
echo
echo "Build typically takes 3-5 minutes."
