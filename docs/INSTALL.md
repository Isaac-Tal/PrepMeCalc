# Installation guide

You need your calculator, its USB cable, and a Windows or macOS computer.

## 1. Install TI Connect CE

1. Go to [TI Connect CE](https://education.ti.com/en/products/computer-software/ti-connect-ce-sw) on TI's website and download the version for your computer. It is free.
2. **Windows:** open the downloaded installer and follow the steps. TI lists Windows 10 and 11.
   **macOS:** open the download and follow the installer. TI lists macOS 14 and 15, on Intel or Apple Silicon with Rosetta 2.

## 2. Download the programs

**One program:** click its Download link in the [program directory](../README.md#program-directory).

**A category or everything:** on the [repository page](https://github.com/Isaac-Tal/PrepMeCalc), click **Code**, then **Download ZIP**. GitHub makes this ZIP from the current files. Then extract it:

- **Windows:** right-click the ZIP, choose **Extract All**, then **Extract**.
- **macOS:** double-click the ZIP in Finder.

The calculator files are in the `programs` folder, sorted by category. The menus are in `programs/launchers`.

If someone sent you a PrepMeCalc ZIP, extract it the same way. Its `.8xp` files are at the top level.

## 3. Send them to the calculator

1. Turn the calculator on and connect it with the USB cable.
2. Open TI Connect CE and choose the **Calculator Explorer** workspace. Your calculator should appear in the list.
3. Drag the `.8xp` files from their folder onto your calculator in TI Connect CE.
4. Click **Send**. Do not unplug the cable until it finishes.

If you are asked where to store a program, choose **RAM**.

## 4. Run a program

1. Press `PRGM`.
2. Pick the program, such as `QUAD`, and press `ENTER`.
3. Press `ENTER` again to start it.

When the screen stops with a moving bar in the corner, press `ENTER` for the next page. To type a negative number, use the `(-)` key, not the minus key. You can type fractions such as `1/2` as answers to prompts.

## 5. Use the menus

`PREPME` opens a menu of categories, and each category menu opens its programs. A menu can run only the programs that are on your calculator, so send the whole category with its launcher. For `PREPME`, send all the files.

After a program finishes, **MAIN MENU** goes back to the menu that opened it, and **QUIT** goes to the home screen.

## Archive and unarchive programs

Archiving moves a program out of RAM so that a memory reset will not erase it. An archived program has a `*` beside its name, and PrepMeCalc menus cannot run it.

1. Press `2nd`, then `+` to open MEMORY.
2. Choose **Mem Management/Delete**, then **Prgm**.
3. Move to the program and press `ENTER` to add or remove the `*`.

## Delete programs

1. Press `2nd`, then `+` to open MEMORY.
2. Choose **Mem Management/Delete**, then **Prgm**.
3. Move to the program, press `DEL`, and confirm.

## Troubleshooting

| What you see | What to do |
|---|---|
| `ERR:UNDEFINED` from a menu | That program is not on the calculator. Send it. |
| `ERR:ARCHIVED` | Unarchive the program, using the steps above. |
| `ERR:MEMORY` | Delete or archive things you do not need. The README lists how much memory each category takes. |
| `ERR:SYNTAX` after typing a number | You probably used the minus key. Choose **Quit**, start again, and use `(-)`. |
| An error after typing `F(X)=` | The function does not exist somewhere the program looked, such as `ln(X)` below 0, or it was mistyped. TI-BASIC cannot catch this. Choose **Quit** and try other values. |
| `ERR:NONREAL ANS` or another error inside a program | Please [report it](https://github.com/Isaac-Tal/PrepMeCalc/issues) with what you typed. |
| The computer does not see the calculator | Turn the calculator on, push the cable in fully, try another USB port, and reopen TI Connect CE. |
| Answers look rounded | Check `MODE`. The programs use your number format, so choose `FLOAT` to see all the digits. |
| A program with the same name exists | Sending the new file replaces it. Rename your own program first if you want to keep it. |
