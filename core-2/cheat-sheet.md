# CompTIA A+ Core 2 (220-1202) cheat sheet

The lists of Core 2 to learn by heart. The reasons behind them are in the [study guide](./guide.md). Print this page, cover the right side, and say the answers aloud.

## Exam

90 questions at most, 90 minutes, pass at 700 of 900. Domains: operating systems 28%, security 28%, software troubleshooting 23%, operational procedures 21%.

## Malware removal, ten steps

1. Investigate and verify
2. Quarantine
3. Disable System Restore
4. Remediate
5. Update anti-malware
6. Scan and remove (Safe Mode, preinstallation environment)
7. Reimage or reinstall
8. Schedule scans, run updates
9. Enable System Restore, make a restore point
10. Educate the user

Each step with pictures and a quiz: [malware removal steps](https://preporato.com/blog/comptia-a-plus-malware-removal-steps).

## Windows tools

```text
taskmgr        Task Manager            stop an app, see the load
eventvwr.msc   Event Viewer            errors with date and time
diskmgmt.msc   Disk Management         partitions and letters
taskschd.msc   Task Scheduler          jobs at a fixed time
devmgmt.msc    Device Manager          drivers
certmgr.msc    Certificate Manager     certificates of the user
lusrmgr.msc    Local Users and Groups  local accounts (not in Home)
perfmon.msc    Performance Monitor     record over a long time
gpedit.msc     Group Policy Editor     rules (not in Home)
msinfo32       System Information      hardware and software list
resmon         Resource Monitor        which file, which process
msconfig       System Configuration    start options, services
cleanmgr       Disk Cleanup            remove old files
dfrgui         Defragment              hard drives only
regedit        Registry Editor         export the key first
```

## Windows commands

```text
chkdsk /f             repair disk errors
chkdsk /r             also look for bad sectors
sfc /scannow          repair Windows files
diskpart              partitions
robocopy /e           copy with all subfolders
robocopy /mir         exact mirror, also deletes
gpupdate /force       get the rules now
gpresult /r           show the rules
net use               connect a shared folder
net user              show accounts
ipconfig /all         full network details
ipconfig /renew       ask DHCP for a new address
ipconfig /flushdns    forget saved names
ping                  is it there?
tracert               the path
pathping              losses on the path
nslookup              ask DNS
netstat -ano          connections with the process number
```

The full page with a quiz: [command line list](https://preporato.com/blog/comptia-a-plus-command-line-list).

## Linux permissions

```text
read 4   write 2   execute 1        owner, group, others

755   rwxr-xr-x     programs and folders
644   rw-r--r--     normal files
640   rw-r-----     only owner and group
600   rw-------     private files
```

- `/etc/passwd` accounts. `/etc/shadow` passwords. `/etc/hosts` local names. `/etc/fstab` disks. `/etc/resolv.conf` DNS server.
- `apt` on Debian and Ubuntu. `dnf` on Fedora and Red Hat.

## File systems

- NTFS: Windows. ReFS: Windows servers. ext4, XFS: Linux. APFS: Apple.
- FAT32: one file has 4 GB at most. exFAT: large files on sticks, for Windows and macOS.
- MBR: 2 TB, 4 primary partitions. GPT: larger drives, 128 partitions in Windows.

## Windows editions

- Not in Home: domain join, incoming Remote Desktop, `gpedit.msc`, full BitLocker control.
- Memory limits: Home 128 GB, Pro 2 TB, Enterprise 6 TB.
- Windows 11: 4 GB memory, 64 GB storage, UEFI, TPM 2.0.

## Permissions

- Over the network: share and NTFS, and the stricter one wins.
- At the PC itself: only NTFS.

## Wi-Fi security

WPA3 is best. WPA2 with AES is good. TKIP, WEP and open networks are weak. Personal = one password. Enterprise = one account for each person, checked by RADIUS.

## MFA

Two different types: something you know, something you have, something you are.

## Backups

- Incremental: since the last backup. Restore = full + all of them.
- Differential: since the last full backup. Restore = full + the last one.
- 3-2-1: three copies, two types of storage, one in a different place.

## Changes

Standard = approved in advance. Normal = review and approval. Emergency = now, documents after it. Each plan has a rollback.

## Evidence

Memory first, then the drive. Work with a copy, check it with a hash, write the chain of custody.

## Destroy a drive

A magnet (degaussing) works on hard drives. It does nothing to an SSD. Ask an outside company for a certificate of destruction.

## Remote access ports

RDP 3389, SSH 22, WinRM 5985 and 5986, VNC 5900. Put RDP behind a VPN.

## Scripts

`.bat` and `.ps1` Windows, `.vbs` old Windows, `.sh` Linux and macOS, `.js` JavaScript, `.py` Python.

---

Test yourself with the [30 Core 2 questions](./practice-questions.md). The first exam has its own [Core 1 cheat sheet](../core-1/cheat-sheet.md).

*Maintained by [preporato.com](https://preporato.com). Not affiliated with CompTIA.*
