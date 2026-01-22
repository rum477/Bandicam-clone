const { app, BrowserWindow, ipcMain, desktopCapturer, dialog } = require('electron');
const path = require('path');
const fs = require('fs');

let mainWindow;

function createWindow() {
  mainWindow = new BrowserWindow({
    width: 400,
    height: 600,
    webPreferences: {
      nodeIntegration: true,
      contextIsolation: false,
      enableRemoteModule: true
    },
    resizable: true,
    title: 'Screen Recorder'
  });

  mainWindow.loadFile('src/index.html');

  // Open DevTools in development
  if (process.argv.includes('--enable-logging')) {
    mainWindow.webContents.openDevTools();
  }
}

app.whenReady().then(createWindow);

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') {
    app.quit();
  }
});

app.on('activate', () => {
  if (BrowserWindow.getAllWindows().length === 0) {
    createWindow();
  }
});

// Handle getting available sources for screen capture
ipcMain.handle('get-sources', async () => {
  const sources = await desktopCapturer.getSources({
    types: ['window', 'screen'],
    thumbnailSize: { width: 150, height: 150 }
  });
  return sources;
});

// Handle saving the recorded video
ipcMain.handle('save-video', async (event, buffer) => {
  const { filePath, canceled } = await dialog.showSaveDialog(mainWindow, {
    defaultPath: `recording-${Date.now()}.webm`,
    filters: [{ name: 'Video', extensions: ['webm'] }]
  });

  if (!canceled && filePath) {
    fs.writeFileSync(filePath, buffer);
    return { success: true, path: filePath };
  }

  return { success: false };
});
