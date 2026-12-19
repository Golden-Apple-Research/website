# Run Pi on Windows

Run Pi either as a native Windows process or inside Windows Subsystem for Linux (WSL). Native Windows uses Git Bash by default for Bash commands and can optionally expose PowerShell to the model. Pi inside WSL uses the Linux environment and its Bash installation.

Follow the main [Quickstart](../get-started-1/quickstart.md) to install and authenticate Pi. Use this page to choose and configure its command environment.

## Choose native Windows or WSL <a href="#choose-native-windows-or-wsl" id="choose-native-windows-or-wsl"></a>

| Environment                               | Command environment                                                      | Use it when                                                       |
| ----------------------------------------- | ------------------------------------------------------------------------ | ----------------------------------------------------------------- |
| Native Windows with Git Bash              | Git Bash for the built-in `bash` tool and `!` commands                   | Your files and development tools primarily live on Windows        |
| Native Windows with the `powershell` tool | PowerShell for model tool calls; Bash remains available for `!` commands | The task depends on PowerShell modules or Windows-native commands |
| WSL                                       | Linux Bash and tools inside the selected WSL distribution                | Your files and toolchain already live in Linux or WSL             |

## Use Git Bash on native Windows <a href="#use-git-bash-on-native-windows" id="use-git-bash-on-native-windows"></a>

For most native Windows users, installing [Git for Windows](https://git-scm.com/download/win) is sufficient.

Pi resolves Bash in this order:

1. `shellPath` from `~/.pi/agent/settings.json`
2. Git Bash at `%ProgramFiles%\Git\bin\bash.exe`
3. Git Bash at `%ProgramFiles(x86)%\Git\bin\bash.exe`
4. Git Bash of the Git for Windows installation whose `git.exe` is on `PATH`, wherever it is installed (Git 2.47 or later)
5. `bash.exe` on `PATH`, including Cygwin, MSYS2, or legacy WSL Bash

Start Pi and enter this command to verify the shell:

```
!printf 'Bash is working\n'
```

If Pi cannot find Bash, it reports the locations it checked. Install Git for Windows, put another Bash executable on `PATH`, or configure `shellPath`.

## Let the model use PowerShell <a href="#let-the-model-use-powershell" id="let-the-model-use-powershell"></a>

The optional `powershell` tool runs commands through `pwsh.exe` when available, then falls back to Windows PowerShell. It starts PowerShell with `-NoProfile -NonInteractive -ExecutionPolicy Bypass`. Administrator-enforced execution policies can still take precedence.

PowerShell discovery checks these locations in order:

1. `pwsh.exe` on `PATH`
2. `%ProgramFiles%\PowerShell\7\pwsh.exe`
3. `powershell.exe` on `PATH`
4. `%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe`

To replace the model-facing `bash` tool with `powershell`, add this to `~/.pi/agent/settings.json`:

```
{
  "defaultTools": ["read", "powershell", "edit", "write"]
}
```

`["-bash", "+powershell"]` does the same while keeping any other default tools you configured.

Restart Pi, then ask it to run a harmless PowerShell command. The `!` and `!!` editor commands continue to use Bash. The `powershell` tool is available only when Pi runs as a native Windows process.

See [Settings](../reference-1/settings-reference.md#tools) for other tool combinations.

## WSL <a href="#wsl" id="wsl"></a>

WSL path conversion on Windows and extra Git branch polling in WSL recognize `/mnt/<drive>`, not custom mount roots.

When using the legacy WSL `bash.exe` launcher from Windows, Pi sends commands over stdin to avoid command-line quoting problems.

## Use a custom Bash executable <a href="#use-a-custom-bash-executable" id="use-a-custom-bash-executable"></a>

Set `shellPath` when Bash is installed somewhere Pi does not discover automatically:

```
{
  "shellPath": "C:\\cygwin64\\bin\\bash.exe"
}
```

JSON uses backslashes for escape sequences. When you write a Windows path with backslashes, write each backslash twice, as shown above.

See [Configure shell commands](configure-shell-commands.md) for command prefixes, aliases, and the complete shell-resolution behavior.

## Choose a terminal <a href="#choose-a-terminal" id="choose-a-terminal"></a>

Windows terminals run Pi through a console host (conhost). Some bundle an up-to-date copy; others use the older one built into Windows, which has bugs that affect Pi.

We recommend [Windows Terminal](https://aka.ms/terminal). It always ships an up-to-date conhost, and Pi is best tested with it.

Last updated: October 2026.

| Terminal                                                                                                                                          | Conhost                                                                                               | Status                                            |
| ------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| [Windows Terminal](https://aka.ms/terminal)                                                                                                       | Bundled, current                                                                                      | Recommended                                       |
| [VS Code](https://code.visualstudio.com/), [Tabby](https://tabby.sh/), [WezTerm](https://wezterm.org/) nightly                                    | Bundled, current                                                                                      | Works                                             |
| [Alacritty](https://alacritty.org/)                                                                                                               | Built-in, unless `conpty.dll` and `OpenConsole.exe` from Windows Terminal are next to `alacritty.exe` | Works only with those files                       |
| WezTerm 20240203 and older                                                                                                                        | Bundled, old                                                                                          | [Known issues](run-pi-on-windows.md#known-issues) |
| Classic console (`cmd.exe` or PowerShell without Windows Terminal), mintty (Git Bash), ConEmu, Cmder, [Hyper](https://hyper.is/), Windows OpenSSH | Built-in                                                                                              | [Known issues](run-pi-on-windows.md#known-issues) |

## Configure Windows Terminal <a href="#configure-windows-terminal" id="configure-windows-terminal"></a>

Windows Terminal reserves or rewrites some modified keys. See [Windows Terminal](configure-your-terminal.md#windows-terminal) to configure `Shift+Enter` and `Alt+Enter`, and [Keybindings](../reference-1/keybindings-reference.md) for Pi's Windows and WSL shortcut defaults.

## Known issues <a href="#known-issues" id="known-issues"></a>

These issues come from conhost. Microsoft has fixed them in its source, but has not said when the built-in conhost will get the fixes.

| Issue                                                                                                                                                                                                                                   | Affects                                                           | Remedy                                                                       |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Switching from fullscreen to regular mode, or `Ctrl+G` from fullscreen, crashes the session ([#9186](https://github.com/earendil-works/pi/issues/9186), [microsoft/terminal#17515](https://github.com/microsoft/terminal/issues/17515)) | Built-in conhost                                                  | Use a terminal with a current conhost, or start Pi with `--tui-mode regular` |
| Text such as `;0;rgb:0000/0000/0000` appears in the prompt, and BEL opens the external editor ([#10256](https://github.com/earendil-works/pi/issues/10256))                                                                             | Built-in conhost behind another terminal: mintty, Windows OpenSSH | Use a terminal with a current conhost                                        |
| Fragments such as `79` or `55` appear in the prompt ([#10717](https://github.com/earendil-works/pi/issues/10717))                                                                                                                       | WezTerm 20240203                                                  | Use WezTerm nightly                                                          |
| In regular mode, each keystroke redraws the input line on a new row ([#6300](https://github.com/earendil-works/pi/issues/6300))                                                                                                         | Built-in conhost, classic console                                 | Use fullscreen mode (the default), or a terminal with a current conhost      |
