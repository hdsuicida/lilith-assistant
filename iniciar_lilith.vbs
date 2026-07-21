Set WshShell = CreateObject("WScript.Shell")
Set FSO = CreateObject("Scripting.FileSystemObject")

pasta = FSO.GetParentFolderName(WScript.ScriptFullName)

WshShell.CurrentDirectory = pasta

WshShell.Run """" & pasta & "\iniciar_lilith.bat""", 0, False