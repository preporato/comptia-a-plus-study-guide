# CompTIA A+ Core 2 (220-1202) practice questions

30 practice questions for Core 2 (220-1202), written for this repo. They cover the exam's four domains by their official weights. 4 of them ask for two answers, and both must be right.

Choose your answer before you open the explanation. Each explanation tells you why the other options are wrong.

The [Core 2 (220-1202) page on Preporato](https://preporato.com/certificates/a-plus-core-2) has more free sample questions, and timed practice tests (paid) with performance-based questions and a score for each domain.

| Domain | Exam weight | Questions here |
|---|---|---|
| Operating Systems | 28% | 8 |
| Security | 28% | 9 |
| Software Troubleshooting | 23% | 7 |
| Operational Procedures | 21% | 6 |

---

### Question 1

*Operating Systems*

A user wants to put a 7 GB video on a new 128 GB stick. Windows says that the file is too large, although the stick is empty. The stick must also work on a Mac, in both directions. What should the technician do?

- **A.** Format the stick with NTFS
- **B.** Change the stick to MBR
- **C.** Format the stick with exFAT
- **D.** Format the stick with ext4

<details>
<summary>Answer</summary>

**C.** The stick has FAT32, and one file can have only 4 GB there. C removes the limit, and Windows and macOS can both write to it. A allows large files, but a Mac only reads it without extra software. D is for Linux. B is a partition table and does not change the file limit.

</details>

### Question 2

*Operating Systems*

A bakery bought a PC with Windows 11 Home. The accountant wants to connect to this PC with Remote Desktop from home. The files and programs must stay. What is the simplest solution?

- **A.** Install Enterprise from a USB stick
- **B.** Open port 3389 in Windows 11 Home
- **C.** Create a second account for the accountant
- **D.** Upgrade the PC to Pro with a product key

<details>
<summary>Answer</summary>

**D.** Home cannot receive a Remote Desktop connection. D adds this function, and all files and programs stay. There is no direct way for A, so it needs a clean installation. B opens a port that no service answers. C gives a sign-in at the PC, but no remote connection.

</details>

### Question 3

*Operating Systems*

Since last night, a scanner stops in the middle of each job. The user installed nothing, but Windows installed updates. Device Manager shows a new date for the scanner driver. What should the technician try first?

- **A.** Roll back the driver
- **B.** Edit the registry
- **C.** Reinstall Windows
- **D.** Replace the scanner

<details>
<summary>Answer</summary>

**A.** The driver changed, and the fault began at the same time, so A is the smallest and most likely repair. C takes hours and is a last step. D costs money, and the scanner worked yesterday. B is risky and not necessary here.

</details>

### Question 4

*Operating Systems*

A technician wants to know if a PC has lost its connection to the DNS server or to the full internet. The technician runs the two commands below. What does the result show?

```text
C:\> ping 8.8.8.8
Reply from 8.8.8.8: bytes=32 time=14ms TTL=117

C:\> ping www.example.com
Ping request could not find host www.example.com.
```

- **A.** The PC has no IP address
- **B.** Name resolution has a fault
- **C.** The gateway is switched off
- **D.** The network cable is broken

<details>
<summary>Answer</summary>

**B.** The PC reaches an address on the internet, so the connection is good. Only the name fails, so B is right. With A, C or D, the first command would fail too.

</details>

### Question 5

*Operating Systems*

After a power cut, a PC reports damaged Windows files. The disk itself has no errors. Which command compares the protected system files with good copies and repairs them?

- **A.** `diskpart`
- **B.** `sfc /scannow`
- **C.** `chkdsk /r`
- **D.** `gpupdate /force`

<details>
<summary>Answer</summary>

**B.** B checks the protected Windows files and replaces the bad ones. C checks the disk and its sectors. D gets the company rules again. A changes partitions, and a mistake there can delete data.

</details>

### Question 6

*Operating Systems*

On a Linux server, only the owner may change `prices.csv`. The members of the group `sales` may read it, and all other users must have no access. Which command is correct?

- **A.** `chmod 460 prices.csv`
- **B.** `chmod 644 prices.csv`
- **C.** `chown 640 prices.csv`
- **D.** `chmod 640 prices.csv`

<details>
<summary>Answer</summary>

**D.** In D, 6 gives the owner read and write, 4 gives the group read, and 0 gives the others nothing. In B, the last 4 lets everyone read. A turns the first two around, so the group can write and the owner cannot. C changes the owner of a file and does not take a permission number for this.

</details>

### Question 7

*Operating Systems*

A Mac user deleted a folder last Tuesday and emptied the Trash. The Mac makes backups to an external drive. Which tool brings the folder back?

- **A.** Time Machine
- **B.** Mission Control
- **C.** Disk Utility
- **D.** Keychain Access

<details>
<summary>Answer</summary>

**A.** A keeps copies from earlier days and can restore the folder from before Tuesday. B shows open windows and desktops. C checks and formats drives. D keeps saved passwords.

</details>

### Question 8

*Operating Systems*

A company must give 60 equal PCs the same Windows, the same settings and the same apps. The PCs are in the office on a fast network. Which TWO methods save the most work? (Select TWO)

- **A.** Multiboot setup
- **B.** Recovery partition
- **C.** Network boot
- **D.** In-place upgrade
- **E.** Image deployment

<details>
<summary>Answer</summary>

**C and E.** E copies one prepared Windows with its apps to all PCs. C starts the PCs from the network, so nobody walks around with 60 sticks. D updates a Windows that is already there and adds no apps. B resets one PC to the state of its maker. A puts several systems on one PC.

</details>

### Question 9

*Security*

At an office door, visitors often walk in behind an employee who used a badge. The company wants a solution that lets only one person through for each badge. What should it install?

- **A.** A magnetometer at the desk
- **B.** A row of steel bollards
- **C.** An access control vestibule
- **D.** A brighter light at the door

<details>
<summary>Answer</summary>

**C.** C has two doors, and only one of them opens at a time, so a second person stays outside. B stops vehicles. A finds metal. D makes people easier to see, but it does not stop them.

</details>

### Question 10

*Security*

A folder has these permissions for the group Interns: share permission Read, NTFS permission Modify. An intern opens the folder from a laptop over the network. What can the intern do?

- **A.** Open nothing at all
- **B.** Read the files only
- **C.** Change the permissions
- **D.** Read and change files

<details>
<summary>Answer</summary>

**B.** Over the network, both permissions apply, and the stricter one wins. That is Read, so B is right. D would be true at the server itself, where only NTFS applies. C needs Full Control. A would need a missing permission or a Deny.

</details>

### Question 11

*Security*

A law office uses one Wi-Fi password for 40 people. Each time somebody leaves, IT must change the password on every laptop and phone. What solves this problem for good?

- **A.** WPA3-Enterprise with RADIUS
- **B.** WPA3-Personal with a longer key
- **C.** MAC filters on the access points
- **D.** WPA2-Personal and a hidden SSID

<details>
<summary>Answer</summary>

**A.** With A, each person signs in with an own account, and IT disables only the account of the person who leaves. B and D still have one password for everyone, and a hidden name is easy to find. C is much work, and an attacker can copy a MAC address.

</details>

### Question 12

*Security*

A PC sends data to an unknown address at night. The antivirus examined all files and found nothing. A security tool shows that PowerShell runs a hidden command in memory. Which type of malware is this?

- **A.** An ordinary keylogger
- **B.** Potentially unwanted adware
- **C.** A boot sector virus
- **D.** Fileless malware

<details>
<summary>Answer</summary>

**D.** D lives in memory and uses tools that belong to Windows, so a file scan finds nothing. C starts from the first sector of the disk, before Windows. A records keys. B shows ads and usually has normal files on the disk.

</details>

### Question 13

*Security*

The accounting team gets a mail from the director's real mailbox. It asks for an urgent payment to a new bank account. The director did not write it. What is the attack, and what is the best protection?

- **A.** Smishing: block all text messages on the company phones
- **B.** A dictionary attack: ask for longer passwords every month
- **C.** Business email compromise: call the director before you pay
- **D.** An evil twin: use the guest network for each bank payment

<details>
<summary>Answer</summary>

**C.** A stolen mailbox that asks for a payment is a business email compromise. A call on a known number stops it, so C is right. A uses text messages. D is a false Wi-Fi network. B guesses passwords from a list, and it does not describe this mail.

</details>

### Question 14

*Security*

A technician found malware on a home PC and disconnected the PC from the network. According to the CompTIA removal steps, what comes next?

- **A.** Educate the user
- **B.** Update the antivirus
- **C.** Disable System Restore
- **D.** Reinstall Windows

<details>
<summary>Answer</summary>

**C.** After the quarantine comes C, because restore points can hold a copy of the malware. B is step 5, after the start of the remediation. D is step 7, and only if the scan does not help. A is the last step.

</details>

### Question 15

*Security*

A hospital replaces 30 laptops with SSDs. An outside company will destroy the drives, and the hospital must prove this later. Which TWO choices are correct? (Select TWO)

- **A.** Degaussing the drives
- **B.** Shredding the drives
- **C.** A certificate of destruction
- **D.** A quick format of each drive
- **E.** A photo of the closed boxes

<details>
<summary>Answer</summary>

**B and C.** B destroys the chips of an SSD, and C is the proof for the hospital. A uses a magnet, and an SSD does not store data with magnetism. D leaves the data on the drive. E does not prove that anybody destroyed something.

</details>

### Question 16

*Security*

A family's router still has the settings from the shop. Which change gives the most protection against a stranger who opens the settings page of the router?

- **A.** Set the 2.4 GHz channel to number 11
- **B.** Change the default admin password
- **C.** Give the PCs static IP addresses
- **D.** Switch off the broadcast of the SSID

<details>
<summary>Answer</summary>

**B.** Default passwords are public, so B closes the settings page for strangers. D hides the name, but simple tools still find the network. A can reduce interference and has nothing to do with security. C changes addresses and stops nobody.

</details>

### Question 17

*Security*

A user signs in to payroll with a password and a PIN. The security team says that this is not multifactor authentication. What should be added?

- **A.** A code from an authenticator app
- **B.** A security question about a pet
- **C.** A longer PIN with eight digits
- **D.** A second password for payroll

<details>
<summary>Answer</summary>

**A.** Multifactor needs two different types of proof. A is something that the user has. A password, a PIN and an answer are all things that the user knows, so B, C and D stay with the same type.

</details>

### Question 18

*Software Troubleshooting*

A PC shows "No operating system found". It worked yesterday, and the user copied photos in the evening. What should the technician check first?

- **A.** Whether the monitor cable is loose
- **B.** Whether the printer driver is new
- **C.** Whether the PC is in the domain
- **D.** Whether a USB stick is in the PC

<details>
<summary>Answer</summary>

**D.** The PC may try to start from the stick with the photos, so D is quick and likely. A would give no message at all. C matters after Windows starts. B cannot stop a PC before Windows.

</details>

### Question 19

*Software Troubleshooting*

After the installation of a new video driver, a PC shows a blue screen at each start. How can the technician remove the driver?

- **A.** Reset the BIOS and use Event Viewer
- **B.** Start normally and use Disk Cleanup
- **C.** Start in Safe Mode and use Device Manager
- **D.** Start from the network and format drive C

<details>
<summary>Answer</summary>

**C.** Safe Mode loads only basic drivers, so the PC starts, and C can remove or roll back the bad one. In B, the normal start fails, and Disk Cleanup does not remove drivers. A does not change drivers. D deletes all files.

</details>

### Question 20

*Software Troubleshooting*

All users can sign in to the domain, except one. Her PC shows a clock that is 20 minutes slow. She types the correct password. What should the technician do?

- **A.** Correct the time on her PC
- **B.** Reset her domain password twice
- **C.** Reinstall her network card
- **D.** Delete her local user profile

<details>
<summary>Answer</summary>

**A.** A Windows domain uses Kerberos, and it accepts a difference of 5 minutes at most. A repairs the sign-in. B does not help, because the password is correct. D deletes local data without a reason. C is wrong, because other network problems are not reported.

</details>

### Question 21

*Software Troubleshooting*

A phone loses half of its battery during the night, although nobody uses it. The battery is one year old. What should the technician look at first?

- **A.** The PIN length of the lock screen
- **B.** The version of the SIM card
- **C.** The brightness of the lock screen
- **D.** The list of battery use for each app

<details>
<summary>Answer</summary>

**D.** D shows which app works in the background, for example one that reads the location all night. C matters only while the screen is on. A and B have no effect on the battery.

</details>

### Question 22

*Software Troubleshooting*

A user installed a free flashlight app from a web page. Now the phone is slow, shows ads, and sends much data at night. Which TWO actions belong to the repair? (Select TWO)

- **A.** Block apps from unknown sources
- **B.** Remove the flashlight app
- **C.** Buy a data plan with more gigabytes
- **D.** Give the app access to the location
- **E.** Turn on the developer mode

<details>
<summary>Answer</summary>

**A and B.** B removes the likely cause, and A closes the way by which it came in. E opens more functions and makes the phone less safe. C pays for the data of the malware. D gives the bad app even more information.

</details>

### Question 23

*Software Troubleshooting*

A page fills the full screen of a PC, plays an alarm and shows a phone number of "Windows support". What should the user do first?

- **A.** Call the phone number
- **B.** Close the browser
- **C.** Reinstall Windows now
- **D.** Pay the small service fee

<details>
<summary>Answer</summary>

**B.** This is a web page and not a message from Windows, which never shows a phone number. B ends it. A connects the user to the criminals. D gives them money and card data. C is far too much for a web page, although a scan afterward is a good idea.

</details>

### Question 24

*Software Troubleshooting*

A technician removed malware from a PC. Now no website opens in any browser, but `ping` to an internet address works. What should the technician check?

- **A.** The size of the recovery partition
- **B.** The resolution of the monitor
- **C.** The proxy settings of the PC
- **D.** The battery of the motherboard

<details>
<summary>Answer</summary>

**C.** Malware often sends the browser through its own proxy. When the malware is gone, the setting stays and points to nothing, so C is right. A connection that answers `ping` is good. A, B and D have no effect on websites.

</details>

### Question 25

*Operational Procedures*

A full backup runs on Sunday night. An incremental backup runs every other night. The drive fails on Wednesday at noon. Which backups does the technician need for a full restore?

- **A.** Sunday, Monday and Tuesday
- **B.** Only Sunday and Tuesday
- **C.** Only Monday and Tuesday
- **D.** Only the one from Tuesday

<details>
<summary>Answer</summary>

**A.** Each incremental backup has only the changes since the one before, so the technician needs the full backup and all later ones, which is A. B is correct for differential backups. C and D have no full backup, so most files would be missing.

</details>

### Question 26

*Operational Procedures*

A technician must install a security update on a server during the night. The maintenance window is from 1:00 to 5:00, and the rollback takes 90 minutes. At what time, at the latest, must the technician decide to go back?

- **A.** 1:30
- **B.** 4:30
- **C.** 5:00
- **D.** 3:30

<details>
<summary>Answer</summary>

**D.** The rollback must also end inside the window. 5:00 minus 90 minutes is D. At C, the window is over. A is too early and leaves almost no time for the update. From B, the rollback would end at 6:00.

</details>

### Question 27

*Operational Procedures*

A technician finds illegal files on a company PC. The PC is on, and the user is not there. The policy names a responsible manager. Which TWO actions are correct? (Select TWO)

- **A.** Inform the manager from the policy
- **B.** Write down who has the PC and when
- **C.** Delete the files so nobody can see them
- **D.** Restart the PC to stop open programs
- **E.** Ask the user about the files by chat

<details>
<summary>Answer</summary>

**A and B.** A follows the policy, and B starts the chain of custody. C destroys evidence. D empties the memory, which can hold evidence too. E warns the person, who could then delete more.

</details>

### Question 28

*Operational Procedures*

A customer shouts on the phone because her printer stopped for the third time this month. What is the best first reaction?

- **A.** Tell her that she uses the printer in a wrong way
- **B.** Listen, stay calm, and repeat the problem back to her
- **C.** Transfer her to a colleague before she can finish
- **D.** Explain that other customers have worse problems

<details>
<summary>Answer</summary>

**B.** B shows that you take the problem seriously, and it checks that you understood it. D makes the problem small. A blames the customer. C means that she must tell the story a fourth time.

</details>

### Question 29

*Operational Procedures*

A colleague sends a script and says that it "cleans old folders". The script contains the line below. Backups of the folder `/data` are important. What happens when it runs?

```bash
rm -rf /data /old
```

- **A.** It asks you before it deletes each file
- **B.** It deletes `/data` and `/old`
- **C.** It moves the two folders to the trash
- **D.** It deletes only `/data/old`

<details>
<summary>Answer</summary>

**B.** The space makes two separate folders, so B is right, and the important folder is lost. D would need `/data/old` without a space. A is wrong, because `-f` never asks. C does not exist here: `rm` has no trash folder.

</details>

### Question 30

*Operational Procedures*

An employee wants to use a public AI chatbot to write a summary of a customer contract. The company has no private AI tool. What should a technician advise?

- **A.** Enter it, but change the language of the text first
- **B.** Enter it, and delete the chat history afterward
- **C.** Enter only the pages that contain the customer's data
- **D.** Do not enter it, and check the company's AI policy

<details>
<summary>Answer</summary>

**D.** A public tool can keep what you type, and the contract is confidential, so D is right. With B, the provider can still have a copy. In A, another language hides nothing. C sends exactly the data that needs protection.

</details>

---

## Where to go next

- Read the domains of your wrong answers again in the [Core 2 (220-1202) study guide](./guide.md):
  - [Operating Systems](./guide.md#domain-1-operating-systems-28)
  - [Security](./guide.md#domain-2-security-28)
  - [Software Troubleshooting](./guide.md#domain-3-software-troubleshooting-23)
  - [Operational Procedures](./guide.md#domain-4-operational-procedures-21)
- Learn the numbers and lists with the [cheat sheet](./cheat-sheet.md).
- Take a timed practice test on the [Core 2 (220-1202) page on Preporato](https://preporato.com/certificates/a-plus-core-2).

Found a mistake in a question? [Open an issue](https://github.com/preporato/comptia-a-plus-study-guide/issues/new?template=outdated-fact.yml) and we will repair it.

*We wrote these questions for this repo. They are not from the real exam. Not affiliated with CompTIA.*
