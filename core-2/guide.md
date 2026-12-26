# CompTIA A+ Core 2 (220-1202) study guide

This guide explains every objective of the A+ Core 2 exam in plain English. Core 2 is the software half of A+: Windows, macOS and Linux, security, software faults, and the way a technician works with people, tickets and data.

Maintained by [preporato.com](https://preporato.com). Facts checked in December 2026 against CompTIA's exam objectives (220-1202, document version 4.0) and CompTIA's exam pages.

---

## Contents

- [Exam format](#exam-format)
- [How to use this guide](#how-to-use-this-guide)
- [Domain 1: Operating Systems (28%)](#domain-1-operating-systems-28)
- [Domain 2: Security (28%)](#domain-2-security-28)
- [Domain 3: Software Troubleshooting (23%)](#domain-3-software-troubleshooting-23)
- [Domain 4: Operational Procedures (21%)](#domain-4-operational-procedures-21)
- [Pairs that people mix up](#pairs-that-people-mix-up)
- [Tasks to do with your own hands](#tasks-to-do-with-your-own-hands)
- [6-week study plan](#6-week-study-plan)
- [Checklist before you book](#checklist-before-you-book)
- [Resources](#resources)

---

## Exam format

| | |
|---|---|
| Exam code | 220-1202 (series V15) |
| Questions | 90 at most: multiple choice, drag and drop, and performance-based |
| Time | 90 minutes |
| Passing score | 700 on a scale from 100 to 900 (Core 1 needs 675) |
| Price in the US | $274 for one try. $359 for a voucher that includes one retake |
| Where | A Pearson VUE test center, or online at home |
| Retakes | No wait before the second try. At least 14 days before the third and each later one |
| You also need | Core 1 (220-1201) from the same series. One exam alone gives no certificate |
| Valid for | 3 years |
| On sale | Since March 25, 2025. CompTIA expects to retire this version in 2028 |

| Domain | Weight | Questions out of 90 (about) |
|---|---|---|
| 1. Operating Systems | 28% | 25 |
| 2. Security | 28% | 25 |
| 3. Software Troubleshooting | 23% | 21 |
| 4. Operational Procedures | 21% | 19 |

People often leave Domain 4 for the last evening, because it looks like common sense. It is a fifth of the exam and has exact terms, such as the types of change and the types of backup.

## How to use this guide

Each section below has the number of the official objective, so you can compare it with [CompTIA's PDF](https://lecbyo.files.cmp.optimizely.com/download/cefedfb2b8a511ef809306d06d323538). Most sections end with traps: pairs and details that are easy to get wrong.

Read a domain, then answer its [practice questions](./practice-questions.md). The lists to learn by heart are in the [cheat sheet](./cheat-sheet.md). For practice on the screen, the [A+ Core 2 page on Preporato](https://preporato.com/certificates/a-plus-core-2#lessons) has 44 interactive lessons, and three of them are free.

---

## Domain 1: Operating Systems (28%)

Eleven objectives, and most of them are about Windows. If you can, install Windows 11 Pro in a virtual machine and open each tool while you read.

### 1.1 Systems and file systems

| System | Where you meet it |
|---|---|
| Windows | Most office PCs |
| macOS | Apple computers only |
| Linux | Servers, and PCs of technical users. Most versions have no license price |
| Chrome OS | Low-price laptops for schools, where most work is in the browser |
| iOS, iPadOS | iPhones and iPads |
| Android | Phones and tablets from many makers |

| File system | Used by | Remember |
|---|---|---|
| NTFS | Windows | Permissions, encryption, large files |
| ReFS | Windows servers | Finds damaged data with check numbers |
| FAT32 | Old sticks and small devices | One file can have 4 GB at most |
| exFAT | Sticks and memory cards | Large files. Windows and macOS can both write to it |
| ext4 | Linux | The usual choice |
| XFS | Linux servers | Very large file systems |
| APFS | macOS, iOS | Apple's own |

**End of life (EOL)** means that the maker no longer sends security updates. Windows 10 came to this point on October 14, 2025. A PC with an EOL system is a risk, even if it works well.

Traps:

- A user cannot copy a 6 GB video to a stick with 60 GB free. The stick has FAT32. Format it with exFAT, after you save the files on it.
- A program is made for one system. A Windows program does not start on Linux or a Mac without extra software.

### 1.2 Install and upgrade

| Way to start the installation | Good for |
|---|---|
| USB stick | One PC |
| Network (PXE) | Many PCs in an office, without a stick |
| Internet-based | A PC that gets the system from the maker |
| Internal partition | Recovery without a stick |

| Type | What happens |
|---|---|
| Clean install | The drive is erased. Use it for a new owner or after malware |
| Upgrade (in-place) | Files, programs and settings stay |
| Image deployment | A prepared copy goes to many equal PCs |
| Zero-touch | A new laptop goes directly to the user, and gets its settings from the internet after sign-in |
| Repair installation | Windows files are written again, and files and programs stay |
| Recovery partition | A hidden part of the drive that can reset the PC |
| Multiboot | Two or more systems on one PC. You choose one at the start |

| Partition table | Largest drive | Partitions | Firmware |
|---|---|---|---|
| MBR | 2 TB | 4 primary | BIOS |
| GPT | Far more than 2 TB | 128 in Windows | UEFI |

Before an upgrade, do four things. Make a backup. Check that the hardware is good enough for the new version. Check that the important programs run on it. Get the drivers.

Traps:

- The installer shows no drive, but the drive is good. It needs the driver of the storage controller. Load it from a stick.
- Windows has a feature update each year, and each version gets updates only for a limited time. A PC that never gets a feature update falls out of support.

### 1.3 Windows editions

| Feature | Home | Pro | Enterprise |
|---|---|---|---|
| Join a domain | No | Yes | Yes |
| Accept Remote Desktop | No | Yes | Yes |
| BitLocker with full control | No | Yes | Yes |
| Group Policy Editor (gpedit.msc) | No | Yes | Yes |
| Largest memory | 128 GB | 2 TB | 6 TB |
| How you buy it | With a PC, or in a shop | The same | A contract for companies |

**Pro for Workstations** is for very strong PCs: up to 6 TB of memory and more processors. An **N** edition has no media player, because of a rule in Europe. You can add the missing part later.

Windows 11 needs a 64-bit processor that is on Microsoft's list, 4 GB of memory, 64 GB of storage, UEFI that supports Secure Boot, and **TPM 2.0**.

You can go from Home to Pro with a product key. The files are not touched, because the Pro parts are on the drive all the time. There is no direct way from Home to Enterprise.

Trap: a user with Windows Home wants to connect to the office PC. Home can start a Remote Desktop connection to another PC. It cannot receive one.

### 1.4 Windows tools

Most of these questions describe a problem and ask which tool you open.

| You want to | Tool | Command |
|---|---|---|
| Stop an app, see what uses the processor or memory | Task Manager | `taskmgr` |
| Read errors with their date and time | Event Viewer | `eventvwr.msc` |
| Make partitions, give a drive a letter | Disk Management | `diskmgmt.msc` |
| Start a job at a fixed time | Task Scheduler | `taskschd.msc` |
| Update a driver or go back to the old one | Device Manager | `devmgmt.msc` |
| See the certificates of the user | Certificate Manager | `certmgr.msc` |
| Make local users and groups | Local Users and Groups | `lusrmgr.msc` |
| Record performance for a long time | Performance Monitor | `perfmon.msc` |
| Set rules for the PC | Group Policy Editor | `gpedit.msc` |
| See all hardware and software in one list | System Information | `msinfo32` |
| See which file or process uses the disk or network | Resource Monitor | `resmon` |
| Change the start, switch services off for a test | System Configuration | `msconfig` |
| Remove files that nobody needs | Disk Cleanup | `cleanmgr` |
| Put the parts of files together on a hard drive | Defragment | `dfrgui` |
| Change a value in the Windows database | Registry Editor | `regedit` |

Task Manager has five parts on the exam. **Processes** shows the apps, and **Performance** shows graphs. **Startup** switches off apps that start with Windows. **Users** shows who is signed in, and **Services** shows programs without a window.

Traps:

- Before you change the registry, export the key. A wrong value can stop Windows.
- Do not defragment an SSD. It has no moving parts, so it gains nothing, and the extra writes use it up.
- A driver that broke something last night: use Roll Back Driver first.

### 1.5 Windows commands

| Command | What it does |
|---|---|
| `cd`, `dir` | Go to a folder, show its files |
| `md`, `rmdir` | Make a folder, remove a folder |
| `robocopy` | Copy many files. `/e` also copies empty folders, `/mir` makes an exact mirror |
| `chkdsk` | Check a disk. `/f` repairs errors, `/r` also looks for bad sectors |
| `format` | Prepare a drive. All files are lost |
| `diskpart` | Change disks and partitions |
| `sfc /scannow` | Check the Windows files and repair them |
| `gpupdate /force` | Get the company rules now |
| `gpresult /r` | Show which rules are active |
| `hostname`, `whoami`, `winver` | Name of the PC, name of the user, version of Windows |
| `net user`, `net use` | Show accounts, connect a shared folder |
| `ipconfig` | Address, mask and gateway. `/all` shows more, `/release` and `/renew` ask for a new address, `/flushdns` empties the name list |
| `ping` | Does the other device answer? |
| `tracert` | Which routers are on the path? |
| `pathping` | At which router do messages get lost? |
| `nslookup` | Which address does the DNS server give for this name? |
| `netstat` | Which connections are open? `-ano` adds the process number |
| `[command] /?` | Help for this command |

A simple order for "the internet does not work":

1. `ipconfig`: does the PC have a good address? If it starts with 169.254, look at DHCP.
2. `ping` the gateway: is the local network good?
3. `ping` an outside address: is the internet connection good?
4. `nslookup` a name: does DNS work?
5. `tracert`: where does the path stop?

Traps:

- `chkdsk` without an option only looks. It repairs nothing.
- If Windows is damaged and `sfc` cannot repair it, run `DISM /Online /Cleanup-Image /RestoreHealth`, then `sfc` again.
- `robocopy /mir` also deletes. Files that are not in the source disappear from the target.

### 1.6 Windows settings

The exam names both places, the old Control Panel and the Settings app. Learn what is behind each name.

| You want to | Open |
|---|---|
| Remove a program | Programs and Features, or Settings > Apps |
| Set a proxy | Internet Options, or Settings > Network and Internet |
| Decide what happens when the lid closes | Power Options |
| See file endings and hidden files | File Explorer Options, View tab |
| Choose the speaker | Sound |
| Make search faster or include file contents | Indexing Options |
| Make text larger, switch on the screen reader | Ease of Access (Accessibility) |
| Correct the time zone | Time and Language |
| Let one app through the firewall | Windows Defender Firewall |
| Change what apps may use: camera, microphone, location | Privacy |

| Power state | What happens |
|---|---|
| Sleep, standby | Work stays in memory. Starts in seconds, uses a little battery |
| Hibernate | Work goes to the drive. Uses no battery, starts more slowly |
| Fast startup | A part of the system is kept on the drive, so the next start is quicker |
| USB selective suspend | Windows switches off a USB port that is not in use |

Trap: show file endings on every PC. With hidden endings, `invoice.pdf.exe` looks like `invoice.pdf`, and the user starts a program.

### 1.7 Windows on a network

| | Workgroup | Domain |
|---|---|---|
| Where the accounts are | On each PC | On a server (domain controller) |
| Good for | A home or a very small office | A company |
| Rules | Set on each PC | Set one time, for all |
| Windows edition | Any | Pro or Enterprise |

A shared folder has a network path: `\\server\folder`. A **mapped drive** gives this path a letter, such as S:. The `net use` command does the same.

When you join a network, Windows asks if it is **public** or **private**. On a public network the PC hides from the others. On a private network it can share folders and printers. Use public in cafes and hotels.

- **VPN:** a closed tunnel to the office. Shared folders of the office need it when you work at home.
- **WWAN:** mobile internet from a SIM in the laptop.
- **Metered connection:** Windows uses less data and waits with some updates.
- **Proxy:** a server that gets web pages for the PC. A wrong proxy setting stops the browser, while `ping` still works.
- **Firewall exception:** a rule that lets one app in. It is better than a firewall that is switched off.

Traps:

- A shared printer or folder does not appear at the office. Look at the network type first: it may be public.
- A PC cannot join the domain. Its DNS setting must point to the DNS server of the company, because the PC finds the domain through DNS.

### 1.8 macOS

| Tool | Its job |
|---|---|
| Finder | Files and folders |
| Dock | The bar with the apps |
| Spotlight | Search for files and apps |
| Mission Control | All windows and desktops at one time |
| Keychain | Saved passwords |
| Time Machine | Backups to a second drive |
| FileVault | Encrypts the drive |
| Disk Utility | Check, erase and format drives |
| Terminal | Command line |
| Force Quit | Closes an app that hangs: Command + Option + Esc |
| Continuity | Copy, call and move work between Apple devices |
| iCloud | Files, messages and calls with the Apple account |

A `.dmg` file is a disk image: open it, then move the app to Applications. A `.pkg` file starts an installer. An `.app` is the program itself. To remove a simple app, put it in the Trash. Its settings stay behind in the Library folder of the user.

Security repairs between the large updates have the name **Rapid Security Response** on the exam. Apple uses a newer name for them today.

Trap: FileVault without the password and without the recovery key means that the data is gone. Keep the key in a different place than the Mac.

### 1.9 Linux

| Command | What it does |
|---|---|
| `ls`, `pwd` | Show files, show the current folder |
| `cp`, `mv`, `rm` | Copy, move or rename, delete |
| `find`, `grep` | Find files, find text in files |
| `chmod`, `chown` | Change permissions, change the owner |
| `cat`, `nano` | Show a file, edit a file |
| `sudo`, `su` | Run one command as root, change to another user |
| `df`, `du` | Free space on disks, size of folders |
| `ps`, `top` | Programs now, programs live |
| `apt`, `dnf` | Install software on Debian and Ubuntu, on Fedora and Red Hat |
| `mount`, `fsck` | Connect a file system, check and repair it |
| `ip`, `ping`, `traceroute` | Addresses, test, path |
| `dig`, `curl` | Ask DNS, get a web page |
| `man` | Help for a command |

**Permissions.** Read is 4, write is 2, execute is 1. Add them for each of three groups: the owner, the group, all others.

```text
chmod 640 report.txt

6 = 4 + 2   owner: read and write
4           group: read
0           others: nothing            ls -l shows  -rw-r-----
```

| File | What is in it |
|---|---|
| `/etc/passwd` | The accounts |
| `/etc/shadow` | The encrypted passwords. Only root can read it |
| `/etc/hosts` | Names that this PC knows without DNS |
| `/etc/fstab` | The disks to connect at the start |
| `/etc/resolv.conf` | The DNS server |

When a Linux PC starts, the bootloader loads the kernel, and the kernel starts systemd. Then systemd starts the services.

Traps:

- `rm` has no trash folder. The file is gone at once.
- Work as a normal user and use `sudo` for one command. Do not sign in as root for daily work.
- A server that hangs at the start after you removed a disk: look for the old line in `/etc/fstab`.

### 1.10 Will the app run?

Compare the requirements of the app with the PC, one line at a time.

- **32-bit or 64-bit.** A 32-bit app runs on 64-bit Windows. A 64-bit app does not run on 32-bit Windows.
- **Graphics.** A dedicated card has its own video memory (VRAM). Integrated graphics borrow from the normal memory. You cannot add VRAM to a card.
- **Memory, storage, processor.** Leave a reserve above the minimum.
- **Hardware token.** Some expensive programs start only when their USB key is in the PC.
- **System.** Check the version and the edition.

You can get an app as a download, on a disc, or as an **ISO file**, which Windows opens like a disc. For many equal PCs, put it in the image.

Before you install, think about the effect. The device can become slow. The network can become full when 200 PCs download at the same time. The help desk needs to know the app, and the company needs licenses and training.

### 1.11 Cloud tools for work

New employees need four things in the cloud: an account, a license, the correct groups, and a synchronized folder.

**Identity synchronization** copies the accounts from the company server to the cloud, so one name and password work in both places. The **license** decides which apps a user has. Synchronization settings decide which folders are also on the laptop.

Trap: a file with a cloud symbol is only online. Before a flight, mark the folder to stay on the device.

---

## Domain 2: Security (28%)

Eleven objectives. Learn the exact words, because the answers often differ by one word: phishing or vishing, rootkit or trojan, WPA2 or WPA3.

### 2.1 Physical and logical security

| Physical measure | What it stops |
|---|---|
| Bollards | Vehicles |
| Fence, lighting, guards, cameras | Unseen visitors |
| Access control vestibule | A second person who walks in behind the first. Two doors, and only one opens at a time |
| Badge reader, smart card, key fob, digital key on a phone | People without permission |
| Biometrics: fingerprint, palm, face, retina, voice | A person with a stolen badge |
| Magnetometer | Metal, such as weapons |
| Motion sensor, alarm | Visitors at night |
| Equipment lock | A laptop that is carried away |

**Logical measures:**

- **Least privilege:** each person gets only the rights that the job needs.
- **Zero Trust:** nobody is trusted because of the place. Each request is checked, also inside the office.
- **ACL:** a list of who may do what.
- **MFA:** two different types of proof: something you know, have or are. A password and a PIN are the same type, so they do not count as two.
- **SSO:** sign in one time, open all apps. **SAML** carries the signed message between the sign-in service and the app.
- **Just-in-time access** and **PAM:** administrator rights for a short time, with approval and a record.
- **MDM** controls phones, **DLP** stops secret data that leaves the company, **IAM** manages identities, and a **directory service** keeps the accounts.

Of the MFA methods, a code by text message or voice call is weak, because a thief can take over the phone number. An authenticator app makes a new code every 30 seconds without the network (TOTP). A hardware token is a separate small device.

### 2.2 Windows security

- **Defender Antivirus** needs two things: real-time protection on, and current definitions.
- **Firewall:** allow an app or open a port. Rules are separate for domain, private and public networks.
- **Accounts:** a **standard** user can work, an **administrator** can change the PC. Leave the Guest account off. The Power Users group is old and has no special rights today.
- **UAC** asks before a program changes the system. A standard user must enter an administrator password.
- **Windows Hello** signs you in with a PIN, a finger or a face. The PIN works only on this one PC.
- **BitLocker** encrypts the full drive. **BitLocker To Go** does this for USB sticks. **EFS** encrypts single files for one account.

**Share and NTFS permissions.** A folder on the network has two locks. NTFS permissions apply always. Share permissions apply only over the network. When both apply, the stricter one wins.

| Share | NTFS | Over the network | At the PC itself |
|---|---|---|---|
| Read | Modify | Read | Modify |
| Full Control | Read | Read | Read |
| Change | Modify | Change | Modify |

A folder gets the permissions of the folder above it. This is **inheritance**. To give one folder different rules, switch inheritance off for it.

**Active Directory** keeps all users and PCs of a company.

| Task | Tool in the directory |
|---|---|
| Give the PC company accounts and rules | Join it to the domain |
| Give rules to a department | Group Policy on its organizational unit (OU) |
| Give access to files | A security group |
| Connect drives at each sign-in | A logon script |
| Private place on the server | A home folder |
| Keep Documents on the server | Folder redirection |

Trap: a user changes to a new department. Move the account to the new OU for its settings, and change the security groups for its files. New groups work after the next sign-in.

### 2.3 Wireless security

| Protocol | Encryption | Judgment |
|---|---|---|
| WPA3 | AES | Best. Each connection has its own secret |
| WPA2 with AES | AES | Good, and works with older devices |
| WPA with TKIP | TKIP | Weak. Do not use it |
| Open | None | Everyone nearby can listen |

**Personal** means one password for everyone. **Enterprise** means that each person signs in with an own account, and a server checks it.

| Server method | Remember |
|---|---|
| RADIUS | Sign-in for Wi-Fi and VPN users |
| TACACS+ | Sign-in for administrators of routers and switches. From Cisco |
| Kerberos | Tickets in a Windows domain. The clocks must agree within 5 minutes |
| Multifactor | A second proof in addition to the password |

Trap: an employee leaves. With Personal, you must change the password on each device. With Enterprise, you disable one account.

### 2.4 Malware

| Type | How you recognize it |
|---|---|
| Trojan | Looks like a useful program. The user installs it |
| Virus | Adds itself to other files and spreads when they run |
| Rootkit | Hides deep in the system, and Windows itself gives wrong answers |
| Boot sector virus | Starts before Windows |
| Ransomware | Encrypts files and wants money |
| Spyware | Collects data in secret |
| Keylogger | Records each key |
| Stalkerware | Watches a person, often from someone close |
| Cryptominer | Uses the processor to earn money. The PC is hot and slow |
| Adware, PUP | Shows ads, or came with another program |
| Fileless | Lives in memory and uses Windows tools, so a file scan finds nothing |

| Tool | What it does |
|---|---|
| Antivirus, anti-malware | Finds known bad files |
| EDR | Watches what each PC does and reacts |
| XDR | The same for PCs, mail, cloud and network together |
| MDR | A service: experts watch for you, day and night |
| Email security gateway | Stops bad mail before a user sees it |
| Software firewall | Blocks connections on the PC |
| Recovery console | Repairs a PC that does not start |
| Reinstall the system | The last and safest way after a rootkit |
| Training | Users learn to see phishing |

### 2.5 Social engineering and attacks

| Trick | Channel or method |
|---|---|
| Phishing | Email to many people |
| Spear phishing | Email made for one person |
| Whaling | The target is a boss |
| Vishing | A voice call |
| Smishing | A text message |
| QR code phishing | A code that opens a false page |
| Shoulder surfing | Someone looks at your screen or keyboard |
| Tailgating | Someone walks through the door behind you |
| Impersonation | Someone plays a role, such as a repair person |
| Dumpster diving | Someone looks in the trash for papers |

| Attack | What happens |
|---|---|
| DoS, DDoS | Too many requests stop a service. DDoS comes from many computers |
| Evil twin | A false Wi-Fi with the name of the real one |
| On-path | The attacker sits between two sides and reads or changes the data |
| Zero-day | An attack on a weak point that has no repair yet |
| Spoofing | A false sender, number or address |
| Brute force | Tries all passwords |
| Dictionary | Tries a list of likely passwords |
| SQL injection | Database commands in a form field |
| Cross-site scripting (XSS) | Bad code in a web page, which runs in the browser of the visitor |
| Business email compromise | A false or stolen mailbox asks for a payment |
| Supply chain | The bad code comes with a trusted product or update |
| Insider | A person who works there |

**Vulnerabilities** are weak points that wait for an attack: systems without updates, without antivirus or firewall, at the end of life, outside the company rules, and private devices (BYOD).

Free lesson: in [Spot the trick](https://preporato.com/lessons/phishing) you decide which messages and visitors are real.

### 2.6 Remove malware

The current exam has ten steps, and the order is part of the question.

1. Investigate and verify the symptoms.
2. Quarantine the infected system.
3. Disable System Restore in Windows Home.
4. Remediate the infected system.
5. Update the anti-malware software.
6. Scan and remove, for example in Safe Mode or in a preinstallation environment.
7. Reimage or reinstall.
8. Schedule scans and run updates.
9. Enable System Restore and make a restore point in Windows Home.
10. Educate the user.

Steps 5 to 7 are the parts of step 4. The reasons help you to remember the order:

- Quarantine comes early, because malware spreads and sends data while you work.
- System Restore goes off before the cleaning, because the restore points can hold a copy of the malware.
- The update comes before the scan, because an old scanner does not know new malware.
- You need step 7 only if step 6 does not remove everything.

Older notes have seven steps. They are for the retired exam 220-1102. We explain each step with pictures in [malware removal steps](https://preporato.com/blog/comptia-a-plus-malware-removal-steps).

### 2.7 Make a workstation safe

**Passwords.** Length helps most. A password must be different for each account, because thieves try a stolen password everywhere. A password manager makes this possible. The exam also lists character types, complexity and expiration.

**Accounts.**

- Change the name and password of the default administrator.
- Disable the Guest account.
- Lock an account after some wrong tries. This stops brute force.
- Limit sign-in hours, and give temporary staff an account that ends on a date.
- Give each user only the necessary rights.

**The PC itself.** Encrypt the drive. Set a BIOS password. Switch off AutoRun, so a found disc or stick starts nothing. Disable services that nobody uses. Lock the screen after some minutes.

**Users.** Lock the screen when you leave (Windows key + L). Sign off at the end of the day. Do not leave a laptop in a car. Do not write passwords on paper.

### 2.8 Make a phone safe

| Measure | Why |
|---|---|
| Screen lock: PIN, face, finger, pattern | The first door. Swipe alone gives no protection |
| Encryption | The data on the phone is unreadable without the PIN |
| Limit of wrong tries | The phone waits longer or erases itself |
| Updates of the system and the apps | Close known holes |
| Locator app | Shows the phone on a map, lets it ring, locks it |
| Remote wipe | Erases a phone that will not come back |
| Remote backup | The data is safe when the phone is gone |
| Antivirus, content filter | Against bad apps and pages |
| MDM and configuration profiles | The company sets all this one time for each phone |

Trap: switch on the locator and the backup when the phone is new. After the loss it is too late.

### 2.9 Destroy or reuse a drive

| Method | Hard drive | SSD |
|---|---|---|
| Shredding, incineration | Works | Works, if the pieces are small |
| Drilling | Works, through all platters | Risky: each chip must be hit |
| Degaussing (strong magnet) | Works, and the drive is dead | Does **not** work. An SSD does not use magnetism |
| Erase or wipe | Writes over all data. The drive can be used again | Use the secure erase of the maker |
| Standard (quick) format | Not safe. The files can come back | Not safe |

If an outside company destroys the drives, ask for a **certificate of destruction**. Follow the local laws for electronic waste and for private data.

Free lesson: [Destroy a drive](https://preporato.com/lessons/destroy-a-hard-drive) shows what stays on the disk after each method.

### 2.10 Make a small router safe

Do these on the first day:

1. Change the default password of the settings page.
2. Update the firmware, and switch on automatic updates.
3. Set WPA3, or WPA2 with AES for older devices.
4. Give the network a name that does not show the maker, your name or your address.
5. Make a guest network for visitors.
6. Switch off UPnP, because it lets programs open ports without a question.
7. Switch off remote management from the internet.
8. Put the router in a place where visitors cannot touch it.

**Port forwarding** sends one port from the internet to one device inside. Close it when nobody needs it. A **screened subnet** is a separate network for servers that the internet must reach, so an attacker who enters one does not reach the office PCs. **Content filtering** blocks types of websites, and **IP filtering** blocks addresses.

Trap: a hidden network name (SSID broadcast off) is not a protection. Simple tools find the network in seconds.

### 2.11 Make a browser safe

- Download the browser only from its maker. A **hash** shows if the file is the original: if one character is different, the file is different.
- Keep the browser updated.
- Install extensions only from the official store, and remove those that you do not use.
- Use a password manager.
- Look for a valid certificate. If the browser warns, do not continue.
- **Private browsing** saves no history on this PC. The provider and the websites still see you.
- **Clearing the cache** repairs pages that look wrong. **Clearing browsing data** also removes history and sign-ins.
- **Secure DNS** encrypts the question for a site name.
- Check the **proxy** setting when all pages go through a strange address.
- Synchronization copies bookmarks and passwords to your other devices. Do not sign in to it on a PC that is not yours.

---

## Domain 3: Software Troubleshooting (23%)

Four objectives: Windows, phones, phone security and PC security.

### 3.1 Windows problems

| Symptom | What to try, in this order |
|---|---|
| Blue screen (BSOD) | Read the stop code. Start in Safe Mode. Go back to the old driver, or remove the new hardware |
| No operating system found | Remove USB sticks. Check the boot order. Then use Startup Repair |
| Windows does not start after an update | Recovery options, uninstall the update, or System Restore |
| Slow PC | Task Manager: which app uses the processor, memory or disk? Then the Startup list |
| Shuts down often | Heat, power, then drivers. Read the Event Viewer |
| A service does not start | Read the error in the Event Viewer, start the service it depends on, set it to Automatic |
| An app crashes | Update it, repair it, then install it again |
| Low memory warning | Close apps, look for one that grows all the time, add memory |
| "Not enough USB controller resources" | Too many devices on one controller. Move some to a different port or to USB 2.0 |
| System is unstable | Reliability Monitor shows on which day the errors began and what was installed |
| Slow sign-in | A very large profile on the server. Move files out of it |
| Wrong time, sign-in to the domain fails | Correct the clock and the Windows Time service |

**Safe Mode** starts Windows with only the most necessary drivers. If the problem is gone there, a driver or a program that you added is the cause.

Trap: use the smallest repair first. A clean installation repairs almost everything, and it is almost never the first answer.

### 3.2 Phone problems

| Symptom | What to try |
|---|---|
| An app does not open or crashes | Close it, restart the phone, update the app, clear its cache, install it again |
| An app does not install or update | Free storage, a Wi-Fi connection, the version of the system |
| The system does not update | Storage, battery charge, Wi-Fi, and whether the phone is too old |
| Slow | Close apps, free storage, restart |
| Battery empty too soon | The battery page shows which app uses it. Location all day is a usual cause |
| Random restarts | Update the system, remove the newest app, check the battery |
| Bluetooth, Wi-Fi or NFC fails | Airplane mode off, function on. Then remove the pairing or the network and add it again |
| The screen does not turn | Auto-rotate is off |

If nothing helps, make a backup and reset the phone to factory settings. This is the last step.

### 3.3 Phone security problems

| Risk | Why it is dangerous |
|---|---|
| Unofficial app store | Nobody checks the apps |
| Developer mode | Opens functions for tests, such as control over USB |
| Root access, jailbreak | Removes the protection of the system. Many company apps refuse to start |
| App spoofing | A false app copies the name and the icon of a real one |

Signs of a bad app:

- High data use at night, or a warning from the data limit
- Many ads and false security warnings
- A slow phone, or no internet although the signal is good
- Private files on the web

What to do: disconnect the phone from networks, remove the app, switch off installation from unknown sources, scan the phone, and update it. Change the passwords from a different, clean device. If the signs come back, reset the phone.

### 3.4 PC security problems

| Symptom | What it usually is |
|---|---|
| A page fills the screen: "Your PC is infected, call this number" | A false alarm in the browser. Close the browser, do not call |
| Ads in the corner, also with the browser closed | A website has permission for notifications. Remove it |
| Many pop-ups, a new search page, redirects | A bad extension or adware |
| Certificate warnings on many sites | A wrong clock, or a program between the browser and the sites |
| No internet after malware was removed | The proxy setting still points to the malware |
| Files are renamed and do not open | Ransomware. Disconnect the PC from the network at once |
| Windows updates fail | Malware can stop them, so scan the PC. Low storage is another cause |
| Friends get mail that you did not send | Your mail account is open to someone. Change the password and switch on MFA |

Trap: a real security message from Windows never has a telephone number.

---

## Domain 4: Operational Procedures (21%)

Ten objectives about the way a professional works.

### 4.1 Tickets and documents

A good ticket lets a stranger continue your work. It has the user, the device, a clear description, a category, the severity, notes on each step, and the solution.

| Weak description | Strong description |
|---|---|
| "PC is broken" | "PC-07 switches off after about 10 minutes in video calls. No error message" |
| "Fixed it" | "Fan was full of dust. Cleaned it. Ran a 30-minute call as a test, no shutdown" |

**Escalation** means that you give the ticket to someone with more skill or more rights. Do it early, with all your notes.

| Document | What it is for |
|---|---|
| Asset list, asset tag | Which device exists, where it is, who has it |
| CMDB | All systems and how they depend on each other |
| SLA | How fast you must answer and repair. Internal, or with an outside company |
| SOP | The fixed steps of a repeated task, such as the installation of an app |
| Onboarding and offboarding list | What a new employee needs, and what you take back when one leaves |
| Incident report | What happened, when, and what you did |
| Knowledge base | Solutions that others can use again |

The **procurement life cycle** goes from the request, approval and purchase to the use and the disposal of a device. Keep the warranty and license dates in the asset list.

### 4.2 Change management

A change without a plan is a frequent cause of outages. A change request has these parts: purpose, scope, date and time, affected systems, risk, rollback plan, backup plan, sandbox test, responsible persons, approval, and acceptance by the users.

| Type of change | Meaning |
|---|---|
| Standard | Low risk, done often, approved in advance |
| Normal | Needs a review and an approval, often by the change board |
| Emergency | Must happen now, for example against an attack. The documents follow after it |

- **Maintenance window:** the hours in which changes are allowed.
- **Change freeze:** a time without changes, for example before a holiday sale.
- **Rollback plan:** how you go back to the old version, and how long this takes.
- **Peer review:** a colleague reads the plan before it goes to the board.

Trap: the rollback must also fit into the maintenance window. If the window ends at 6:00 and the rollback needs three hours, you must decide before 3:00.

### 4.3 Backups

| Type | What it copies | For a restore you need |
|---|---|---|
| Full | Everything | The full backup |
| Incremental | Changes since the last backup of any type | The full one and **all** incremental ones |
| Differential | Changes since the last full backup | The full one and the **last** differential one |
| Synthetic full | Joins the full one and the later ones into a new full one, without reading the PC again | The synthetic full backup |

Example: a full backup on Sunday, then one backup each night. The drive dies on Thursday morning. With incremental backups you need four pieces: Sunday, Monday, Tuesday and Wednesday. With differential backups you need two: Sunday and Wednesday.

- **3-2-1 rule:** three copies, on two types of storage, one of them in a different place.
- **Grandfather-father-son:** keep daily, weekly and monthly copies for different times.
- **Test:** restore some files regularly. A green check mark says only that a copy exists.
- **In-place** restore writes over the old files. **Alternative location** puts them in another folder, so you can compare first.

### 4.4 Safety

- **Static electricity (ESD).** You feel a spark only at some thousand volts, and a chip can die at much less. Wear a wrist strap that is connected to the ground, work on a mat, and keep parts in antistatic bags.
- **Power.** Pull the cord before you open a PC. Remove the strap before you work near high voltage. Never open a power supply or an old tube monitor.
- **Lifting.** Bend your knees, keep the back straight and the load near the body. Take a second person for heavy things.
- **Fire.** Use an extinguisher for electrical fires. In the US this is class C. Never use water.
- **Dust and toner.** Wear safety goggles and an air filter mask.
- **Cables.** Fix them, so that nobody falls.
- **Law.** Follow the rules of your country for work safety and waste.

Trap: a part that got a static shock can work today and fail next month.

### 4.5 Environment

| Power problem | Meaning | Protection |
|---|---|---|
| Surge | Too much voltage for a moment | Surge suppressor |
| Brownout | Voltage too low for some time | UPS |
| Blackout | No power | UPS, which gives you some minutes to save and shut down |

- **Safety data sheet (MSDS or SDS):** tells you how to handle, store and dispose of a dangerous material. Read it before you clean up toner or battery acid.
- **Batteries, toner, old devices:** bring them to recycling. They do not belong in the normal trash.
- **Air.** High humidity makes rust, and dry air makes static. Leave free space for the vents.
- **Cleaning.** Use short blows of compressed air for the inside. Hold the fan. Do not use a normal vacuum cleaner in a PC, because it makes static. For toner, use a special toner vacuum.

### 4.6 Evidence, licenses and private data

When you find something illegal or an attack, your work changes: you now protect evidence.

1. Tell the correct person: your manager, the security team or the police, as the policy says.
2. Save the data that disappears first. This is the **order of volatility**: memory, then the drive, then the backups.
3. Make a copy of the drive and work with the copy. A **hash** shows that the copy is equal.
4. Write down everything.
5. Keep the **chain of custody**: a list of who had the evidence, when and where.

| License | Meaning |
|---|---|
| Personal | For private use only |
| Corporate | For a number of users in a company |
| Perpetual | Paid one time, valid without an end date |
| Open source | The code is public, and you can use it under its rules |
| EULA | The contract that you accept when you install |
| DRM | Technology that stops copying |

| Regulated data | Example |
|---|---|
| Credit card data | Card number, expiry date |
| Government-issued data | Passport or social security number |
| PII | Name together with address or birth date |
| Healthcare data | Diagnosis, treatment |

**Data retention** tells you how long you must keep data, and when to delete it. An **NDA** is a promise to keep secrets. An **AUP** tells employees what they may do with company devices. A **splash screen** shows rules before the sign-in.

Trap: do not switch the PC off first. The memory is empty after that, and it can hold the best evidence.

### 4.7 Work with people

Most of these questions have one polite answer that also solves the problem. Look for it.

- Dress for the place: formal or business casual.
- Use plain words. Say "the box under your desk" if the customer does not know "the UPS".
- Listen to the end. Do not interrupt.
- Ask **open questions** ("What did you see on the screen?"), then repeat the answer in your own words.
- With an angry customer: stay calm, do not defend yourself, do not judge, say what you will do now.
- If you will be late, call before the agreed time.
- No private calls, texts or social media at the customer.
- Offer options for repair or replacement, give a written report, and call later to ask if everything works.
- Private papers or an open mailbox on the desk: ask the customer to put them away. Do not read them, and do not talk about them.
- Use professional titles, and respect other cultures.

### 4.8 Scripts

| File | Language | Where it runs |
|---|---|---|
| `.bat` | Batch | Windows command line |
| `.ps1` | PowerShell | Windows, and also other systems |
| `.vbs` | VBScript | Windows. Microsoft is removing it |
| `.sh` | Shell script | Linux, macOS |
| `.js` | JavaScript | Browsers, Node.js |
| `.py` | Python | All systems, if Python is installed |

People use scripts to restart machines, connect network drives, install apps, make backups, collect information and start updates.

Read a script before you run it. It can bring malware, change a setting without a message, or use all the memory. One small error is enough: `rm -rf /data /old` deletes two folders, and `rm -rf /data/old` deletes one. Test it on a machine that nobody needs.

Free lesson: [Read the script first](https://preporato.com/lessons/read-a-script) has scripts in six languages with a problem in some of them.

### 4.9 Remote access

| Method | Use | Security |
|---|---|---|
| RDP | Full Windows desktop | Never open port 3389 to the internet. Use a VPN |
| VPN | The path into the office network | Use MFA |
| VNC | Screen of many systems | Often weak encryption. Send it through SSH or a VPN |
| SSH | Command line of Linux and network devices | Encrypted. Check the fingerprint at the first connection |
| RMM | Watch and manage many PCs from one page | One stolen account opens everything, so use MFA |
| SPICE | Screen of a virtual machine | Encrypt it |
| WinRM | PowerShell commands on other Windows PCs | Ports 5985 and 5986. Prefer 5986 (HTTPS) |
| Screen sharing, video call | Help one user who watches | The user must agree. Share only the window that you need |

Trap: before you connect to a user's PC, ask the user to close private files, and tell them what you will do.

### 4.10 Artificial intelligence

This objective is new in the current exam.

| Word | Meaning |
|---|---|
| Hallucination | An answer that sounds sure and is wrong |
| Bias | Unfair results, because the training data was one-sided |
| Accuracy | Check each answer against a good source before you use it |
| Plagiarism | Text or code of another person without the source |
| Public AI | Anyone can use it. The provider may keep what you type |
| Private AI | Runs under the control of your company, with its own data |

The policy of the company decides which tool you may use and for what. Never put passwords, customer data or internal documents in a public tool. AI is also inside other apps, such as a ticket system, and the same rules apply there.

---

## Pairs that people mix up

| This | And this |
|---|---|
| Incremental: changes since the last backup | Differential: changes since the last full backup |
| Sleep: work in memory | Hibernate: work on the drive |
| BitLocker: the full drive | EFS: single files |
| `gpupdate`: gets the rules | `gpresult`: shows the rules |
| `chkdsk`: the disk | `sfc`: the Windows files |
| `tracert`: the path | `pathping`: lost messages on the path |
| Share permissions: only over the network | NTFS permissions: always |
| OU: rules for a department | Security group: access to files |
| RADIUS: users of Wi-Fi and VPN | TACACS+: administrators of network devices |
| Phishing: email | Vishing: voice. Smishing: text message |
| Spear phishing: one chosen person | Whaling: that person is a boss |
| Brute force: all combinations | Dictionary: a list of likely words |
| EDR: a tool | MDR: a service with people |
| Standard change: approved in advance | Normal change: needs an approval each time |
| Brownout: low voltage | Blackout: no voltage |
| `chmod`: permissions | `chown`: owner |

## Tasks to do with your own hands

- Install Windows 11 in a virtual machine, make a snapshot, and go back to it.
- Find a failed service in the Event Viewer, and set its start type.
- Make a partition and give it a letter, first in Disk Management, then in `diskpart`.
- Share a folder. Give one user Read on the share and Modify in NTFS, and test the result from a second PC.
- Turn BitLocker on in a Pro installation and save the recovery key.
- Repair Windows files with `sfc /scannow`.
- On Linux, make a file that only you can read and write (`chmod 600`).
- Put the ten malware steps in order from memory.
- Read the settings page of your router and compare it with the list in 2.10.
- Restore one file from your own backup.

## 6-week study plan

This plan needs about eight hours a week. There is a slower 10-week version in [our article on the Core 2 objectives](https://preporato.com/blog/comptia-a-plus-core-2-220-1202-certification-complete-guide-2026).

| Week | Study | Then do |
|---|---|---|
| 1 | 1.1 to 1.4: systems, installation, editions, tools | Install Windows in a virtual machine and open each tool |
| 2 | 1.5 to 1.7: commands, settings, networks | Type each command and read its `/?` page |
| 3 | 1.8 to 1.11: macOS, Linux, apps, cloud | Do the permission exercise on a Linux machine |
| 4 | 2.1 to 2.6: access, Windows security, Wi-Fi, malware, attacks | Write the ten malware steps from memory |
| 5 | 2.7 to 2.11 and Domain 3: hardening and faults | Answer the [30 practice questions](./practice-questions.md) here |
| 6 | Domain 4, then your weakest domain | Take full practice tests with a timer |

## Checklist before you book

- [ ] I can name the tool for each problem in 1.4.
- [ ] I know what each command in 1.5 shows or changes.
- [ ] I can read `chmod 754` without help.
- [ ] I can say which permission wins, share or NTFS.
- [ ] I can write the ten malware steps in order.
- [ ] I know the difference between incremental and differential, and what a restore needs.
- [ ] I can explain the three types of change.
- [ ] I pass timed practice tests with 80% or more, two times in a row.

The last point is our advice. CompTIA's scale goes from 100 to 900, so a score of 700 is not a percentage.

## Resources

- [CompTIA's A+ page](https://www.comptia.org/en-us/certifications/a/core-1-and-2-v15/) and the [official Core 2 objectives (PDF)](https://lecbyo.files.cmp.optimizely.com/download/cefedfb2b8a511ef809306d06d323538)
- [Core 2 cheat sheet](./cheat-sheet.md) and [30 practice questions](./practice-questions.md) in this repo
- Pages with pictures and a quiz: [command line list](https://preporato.com/blog/comptia-a-plus-command-line-list), [malware removal steps](https://preporato.com/blog/comptia-a-plus-malware-removal-steps)
- [A+ Core 2 on Preporato](https://preporato.com/certificates/a-plus-core-2): free sample questions, timed practice tests (paid) and the 44 interactive lessons (3 free, the others with Preporato Pro)
- The first exam: [Core 1 study guide](../core-1/guide.md)

---

*Not affiliated with CompTIA. CompTIA and A+ are trademarks of CompTIA, Inc.*
