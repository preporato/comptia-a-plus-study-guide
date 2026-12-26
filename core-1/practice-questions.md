# CompTIA A+ Core 1 (220-1201) practice questions

30 practice questions for Core 1 (220-1201), written for this repo. They cover the exam's five domains by their official weights. 4 of them ask for two answers, and both must be right.

Choose your answer before you open the explanation. Each explanation tells you why the other options are wrong.

The [Core 1 (220-1201) page on Preporato](https://preporato.com/certificates/a-plus-core-1) has more free sample questions, and timed practice tests (paid) with performance-based questions and a score for each domain.

| Domain | Exam weight | Questions here |
|---|---|---|
| Mobile Devices | 13% | 4 |
| Networking | 23% | 7 |
| Hardware | 25% | 8 |
| Virtualization and Cloud Computing | 11% | 3 |
| Hardware and Network Troubleshooting | 28% | 8 |

---

### Question 1

*Mobile Devices*

A technician replaced the cracked lid of a laptop. The laptop now finds the Wi-Fi only when it stands next to the access point. The same wireless card worked well before the repair. What should the technician check first?

- **A.** The driver version of the wireless card
- **B.** The channel width of the access point
- **C.** The airplane mode switch of the laptop
- **D.** The antenna wires on the wireless card

<details>
<summary>Answer</summary>

**D.** The antennas are in the lid, and their wires go to the card. They are easy to leave loose after a lid repair, so D is right. A did not change during the repair. B would hurt all devices in the room. With C on, the laptop would find no network at all.

</details>

### Question 2

*Mobile Devices*

A sales employee has one USB-C laptop. At the desk, one cable must charge the laptop and connect two monitors, a wired network and a keyboard. Which accessory fits best?

- **A.** A Bluetooth multipoint adapter
- **B.** A powered docking station
- **C.** An unpowered card reader
- **D.** A four-port USB 2.0 hub

<details>
<summary>Answer</summary>

**B.** B has its own power supply, so it can charge the laptop and run monitors and a network port over one cable. D has no video outputs and no network port. C only reads memory cards. A connects wireless devices, but it cannot charge a laptop or run monitors.

</details>

### Question 3

*Mobile Devices*

An employee wants to read company mail on a private phone. The company must be able to remove its data when the employee leaves, and it must not touch the private photos. Which solution is best?

- **A.** A full remote wipe on the last day
- **B.** A forwarding rule to private mail
- **C.** A managed work profile through MDM
- **D.** A shared mailbox with one password

<details>
<summary>Answer</summary>

**C.** C keeps work apps and data in a separate area, and the company can delete only that area. B moves company mail to a place that the company cannot control. A also erases the photos. D gives no control over the phone, and nobody can see who used the password.

</details>

### Question 4

*Mobile Devices*

A user tries to connect a new Bluetooth headset to a tablet. The headset is charged and switched on. Bluetooth is on in the tablet, but the headset is not in the list. What should the user do next?

- **A.** Put the headset in pairing mode
- **B.** Enter 0000 in the Wi-Fi password field
- **C.** Reset the tablet's network settings
- **D.** Turn off the tablet's location services

<details>
<summary>Answer</summary>

**A.** A Bluetooth accessory is visible to new devices only in pairing mode, so A is the next step. C deletes saved networks and is too much for this problem. B mixes two things: a PIN such as 0000 is for the pairing itself, after the headset is in the list. D has no effect on a headset.

</details>

### Question 5

*Networking*

A new firewall is in place. Users can open web pages and send mail, but the mail app on their PCs shows no new messages. All phones and PCs of a user must show the same mailbox. Which port must the technician open?

- **A.** 389
- **B.** 110
- **C.** 25
- **D.** 143

<details>
<summary>Answer</summary>

**D.** IMAP uses port D. It receives mail and leaves it on the server, so all devices show the same mailbox. B is POP3, which usually moves the mail to one device. C is SMTP, and sending already works. A is LDAP, the company directory.

</details>

### Question 6

*Networking*

A clinic installs three access points on one floor, all with 2.4 GHz radios. Each access point can hear the other two. Which channel plan causes the least interference?

- **A.** 1, 3 and 5 at 40 MHz
- **B.** 1, 6 and 11 at 20 MHz
- **C.** 1, 4 and 8 at 20 MHz
- **D.** 6, 6 and 6 at 40 MHz

<details>
<summary>Answer</summary>

**B.** At 2.4 GHz only channels 1, 6 and 11 do not overlap, and only with a width of 20 MHz, so B is right. In C, neighbors such as 1 and 4 overlap. In D, all three share the same channel, and 40 MHz covers most of the band. A overlaps almost completely.

</details>

### Question 7

*Networking*

A printer gets a different IP address after each long weekend, and then users cannot print. The administrator wants the printer to stay on DHCP and always get the same address. What should the administrator configure?

- **A.** An exclusion for the printer's IP address
- **B.** A static address in the printer's menu
- **C.** A reservation for the printer's MAC address
- **D.** A shorter lease time for the full scope

<details>
<summary>Answer</summary>

**C.** With C, the DHCP server gives this printer the same address each time. A tells the server never to give that address, so the printer would get another one. D makes the problem more frequent. B works too, but then the printer is no longer on DHCP.

</details>

### Question 8

*Networking*

A company moved its mail to a cloud provider. Other companies now mark its messages as spam. Which DNS record type holds the list of servers that may send mail for the domain?

- **A.** TXT
- **B.** CNAME
- **C.** MX
- **D.** AAAA

<details>
<summary>Answer</summary>

**A.** SPF is the list of allowed senders, and it is stored in a A record. B is an alias for another name. D holds an IPv6 address. C names the server that receives mail for the domain, and it says nothing about who may send.

</details>

### Question 9

*Networking*

A new ceiling access point needs 25 W. The switch in the cabinet has no Power over Ethernet, and there is no power socket on the ceiling. Which solution costs the least work?

- **A.** A longer patch cable to the ceiling
- **B.** An 802.3at injector in the cabinet
- **C.** A media converter at the access point
- **D.** An 802.3af injector in the cabinet

<details>
<summary>Answer</summary>

**B.** B adds up to 30 W to the network cable, enough for 25 W, and the old switch stays. D gives only 15.4 W. A carries no power if nothing puts power into it. C changes between copper and fiber and needs power itself.

</details>

### Question 10

*Networking*

A PC cannot open any website. The technician runs a command and sees the output below. What does the address tell the technician?

```text
Ethernet adapter Ethernet:
   IPv4 Address. . . . . : 169.254.83.107
   Subnet Mask . . . . . : 255.255.0.0
   Default Gateway . . . :
```

- **A.** The PC uses a wrong DNS server address
- **B.** The PC has a public address by mistake
- **C.** The router blocks the PC with a firewall
- **D.** The PC got no answer from a DHCP server

<details>
<summary>Answer</summary>

**D.** Windows gives itself an address that starts with 169.254 when no DHCP server answers, so D is right. With A, the PC would have a normal address and only names would fail. With C, the address would be normal too. B is wrong, because 169.254 addresses are never used on the internet.

</details>

### Question 11

*Networking*

A technician must find both ends of one unlabeled cable among 60 cables in a ceiling, then attach a new RJ45 plug to it. Which TWO tools does the technician need? (Select TWO)

- **A.** Wi-Fi analyzer
- **B.** Toner probe
- **C.** Punchdown tool
- **D.** Loopback plug
- **E.** Crimper

<details>
<summary>Answer</summary>

**B and E.** B sends a tone into one end and finds it at the other end. E presses the plug onto the cable. C is for patch panels and wall sockets, which have no plug. D tests a network port. A shows wireless networks and cannot find a cable.

</details>

### Question 12

*Hardware*

A designer needs a monitor on which colors look correct, also for a customer who looks from the side. Speed is not important. Which panel type should a technician recommend first?

- **A.** CCFL
- **B.** TN
- **C.** IPS
- **D.** VA

<details>
<summary>Answer</summary>

**C.** C panels have correct colors and keep them when you look from the side. B panels are fast and cheap, but colors change with the angle. D panels have the best contrast of the LCD types and change a little from the side. A is a type of lamp behind old LCD panels.

</details>

### Question 13

*Hardware*

A user bought a cable with a USB-C plug on both ends. It charges the laptop, but the external monitor stays black. The same port and monitor work with a cable from a colleague. What is the most likely cause?

- **A.** The new cable has no wires for video
- **B.** The monitor needs a new power supply
- **C.** The USB-C port of the laptop is broken
- **D.** The laptop needs a higher resolution

<details>
<summary>Answer</summary>

**A.** USB-C is only the shape of the plug. Some cables carry only power and slow data, so A fits. D cannot make a monitor black when another cable works. B and C are not possible, because the same monitor and port work with the other cable.

</details>

### Question 14

*Hardware*

A technician installs two equal memory modules in a board with four slots. The slots have the names A1, A2, B1 and B2, and the PC must use dual channel. The manual recommends the second slot of each channel. Which slots are correct?

- **A.** A1 and B2
- **B.** B1 and B2
- **C.** A2 and B2
- **D.** A1 and A2

<details>
<summary>Answer</summary>

**C.** The letters are the channels, and the second slot of each channel is number 2, so C is right. B and D put both modules in one channel. A uses two channels, but A1 is the first slot, which this manual does not recommend.

</details>

### Question 15

*Hardware*

A file server has four drives of 4 TB. The owner wants to lose no data when any two drives fail at the same time. Which RAID level fits, and how much space can the owner use?

- **A.** RAID 5 with 12 TB
- **B.** RAID 6 with 8 TB
- **C.** RAID 0 with 16 TB
- **D.** RAID 10 with 8 TB

<details>
<summary>Answer</summary>

**B.** B survives any two failed drives, and two of the four drives are used for parity. A survives only one. D survives two failures only if they are in different mirrors, so "any two" is not safe. C loses all data with the first failure.

</details>

### Question 16

*Hardware*

A laptop has one M.2 slot. The manual says that the slot supports "PCIe only". A user puts in an M.2 SATA SSD, and the drive does not appear in the UEFI. What should the technician do?

- **A.** Connect a SATA power cable
- **B.** Change the file system to exFAT
- **C.** Enable Secure Boot in the UEFI
- **D.** Install an M.2 NVMe SSD

<details>
<summary>Answer</summary>

**D.** M.2 is only the shape. This slot speaks PCIe, so it needs an NVMe drive, which is D. B is not possible on a drive that the PC cannot see. A does not exist for M.2 drives, because they get power from the slot. C checks startup software and does not change the slot.

</details>

### Question 17

*Hardware*

A gamer adds a video card with one 8-pin power plug. The PC starts, but it switches off each time a game loads. Without the card, the PC is stable. What should the technician check first?

- **A.** The wattage of the power supply
- **B.** The size of the paging file
- **C.** The speed of the case fans
- **D.** The refresh rate of the monitor

<details>
<summary>Answer</summary>

**A.** A video card needs the most power when a game loads. If the supply is too weak, the PC switches off, so A comes first. C would show as slow overheating over some minutes. D changes the picture and does not switch a PC off. B is about memory on the drive.

</details>

### Question 18

*Hardware*

A company wants PCs that start only trusted software, and it wants to keep encryption keys in a chip inside each PC. Which TWO UEFI features should the technician enable? (Select TWO)

- **A.** Hyper-Threading
- **B.** TPM
- **C.** Wake on LAN
- **D.** Secure Boot
- **E.** Boot password

<details>
<summary>Answer</summary>

**B and D.** D checks the signature of the startup software. B is the chip that keeps keys, for example for BitLocker. C starts a PC over the network. A lets one processor core do two jobs. E asks for a password at the start, but it does not check software or keep keys.

</details>

### Question 19

*Hardware*

A print shop has a new printer that understands PostScript and PCL. The designers say that logos and thin lines look different from the file. The office uses the PCL driver. What should the technician do first?

- **A.** Move the printer to a print server
- **B.** Replace the drum and the toner
- **C.** Install the PostScript driver
- **D.** Enable duplex in the driver settings

<details>
<summary>Answer</summary>

**C.** PostScript describes graphics exactly, so design work usually prints better with it, and C costs nothing. B helps with lines, spots or pale pages, and there are none. D prints on both sides. A changes how the users share the printer and not how it draws.

</details>

### Question 20

*Virtualization and Cloud Computing*

A developer has a laptop with Windows 11 and wants to try a program from an unknown source. The laptop must return to its old state in seconds after the test. Which solution fits best?

- **A.** A container on the server
- **B.** A VM with a snapshot
- **C.** A new partition with GPT
- **D.** A second user account

<details>
<summary>Answer</summary>

**B.** B keeps the program inside the virtual machine, and the snapshot brings the old state back in seconds. With D, the program still runs on the real system. A shares the kernel of its host, and it does not give a separate Windows desktop. C needs a full second installation.

</details>

### Question 21

*Virtualization and Cloud Computing*

A small company wants to publish its own web application. It has two programmers and no administrator, and it does not want to install or update any operating system. Which cloud model fits?

- **A.** PaaS
- **B.** IaaS
- **C.** SaaS
- **D.** VDI

<details>
<summary>Answer</summary>

**A.** With A, the company brings its code, and the provider looks after the servers and the operating system. C is a finished app from somebody else. With B, the company must update the operating system itself. D gives users a full desktop from a server.

</details>

### Question 22

*Virtualization and Cloud Computing*

A shop pays a cloud provider for each hour that a server runs. Before a sale the number of servers grows by itself, and after the sale it falls again. Which TWO cloud terms does this describe? (Select TWO)

- **A.** Metered utilization
- **B.** Multitenancy
- **C.** Elasticity
- **D.** File synchronization
- **E.** Community cloud

<details>
<summary>Answer</summary>

**A and C.** The number of servers follows the demand, which is C. The shop pays for the hours that it uses, which is A. B means that several customers share one system. E is a cloud for organizations with the same needs. D keeps files equal on several devices.

</details>

### Question 23

*Hardware and Network Troubleshooting*

A PC runs well for ten minutes, then the fan becomes loud, the programs become slow, and the PC switches off. After a break it starts again. What is the most likely cause?

- **A.** A swollen network cable plug
- **B.** A wrong boot order in the BIOS
- **C.** An empty battery on the board
- **D.** Dust in the processor cooler

<details>
<summary>Answer</summary>

**D.** A processor that gets too hot first becomes slow and then switches the PC off. D is a typical reason. A only affects the network. C makes the date and time wrong. With B, the PC would not find its operating system at the start.

</details>

### Question 24

*Hardware and Network Troubleshooting*

A desktop PC shows the date January 1 of an old year after each night without power. The user corrects it every morning, and websites show certificate errors until then. What should the technician replace?

- **A.** The power supply
- **B.** The CR2032 battery
- **C.** The SATA data cable
- **D.** The memory module

<details>
<summary>Answer</summary>

**B.** B keeps the clock and the settings while the PC has no power. When it is empty, the date goes back, and certificates look invalid. A would cause power problems. D would cause crashes or beeps. C would make a drive disappear.

</details>

### Question 25

*Hardware and Network Troubleshooting*

A user hears a regular click from an old hard drive. Large files open slowly, but the user can still see all folders. There is no backup. What should the technician do first?

- **A.** Run a full format
- **B.** Update the BIOS
- **C.** Copy the important files
- **D.** Defragment the drive

<details>
<summary>Answer</summary>

**C.** A clicking drive can stop at any moment, so C comes before any repair. D makes the weak drive work hard for hours. A deletes the files that the user needs. B cannot repair a mechanical fault.

</details>

### Question 26

*Hardware and Network Troubleshooting*

The picture on a monitor flashes and looks blue-green. The technician opens the monitor's own menu, and the menu is steady with normal white. What should the technician do next?

- **A.** Check the video cable and its plugs
- **B.** Replace the backlight of the monitor
- **C.** Lower the brightness in the menu
- **D.** Send the monitor back to the maker

<details>
<summary>Answer</summary>

**A.** The monitor makes its menu without the PC. The menu is good, so the monitor is good, and the fault is before it. A is the simple first check. B and D repair a part that works. C changes only the light.

</details>

### Question 27

*Hardware and Network Troubleshooting*

A customer brings a phone. The screen lifts at one side, and the back has a gap. The phone still works. What should the technician do?

- **A.** Put it in the freezer for a short time to cool
- **B.** Charge it to 100% and test the battery health
- **C.** Press the screen down and glue it to the frame
- **D.** Switch it off and treat it as a swollen battery

<details>
<summary>Answer</summary>

**D.** A lifted screen with a gap is a sign of a swollen battery, which can catch fire, so D is right. C presses on the battery. B makes the danger larger. A brings water into the phone and does not make the battery safe.

</details>

### Question 28

*Hardware and Network Troubleshooting*

Video calls in one office sound broken, although the internet speed test is good. A network test shows an average delay of 30 ms that jumps between 5 and 180 ms. What is the problem, and what helps?

- **A.** Attenuation: use a longer patch cable
- **B.** Port flapping: change the DNS server
- **C.** Jitter: give voice priority with QoS
- **D.** Low bandwidth: buy a faster line

<details>
<summary>Answer</summary>

**C.** The delay changes all the time. This is jitter, and voice priority makes the flow even, so C is right. D does not agree with the good speed test. In B, port flapping means that a link goes up and down, and DNS has no effect on it. A makes a weak signal weaker.

</details>

### Question 29

*Hardware and Network Troubleshooting*

A laser printer makes a small black spot on each page, always with the same distance between the spots. Pages from the printer's own menu have the spots too. What is the most likely cause?

- **A.** A frozen Print Spooler
- **B.** A damaged drum or roller
- **C.** An empty toner cartridge
- **D.** A wrong printer driver

<details>
<summary>Answer</summary>

**B.** A round part touches the paper again and again, so damage on it repeats at the same distance. B is right. D gives strange characters. A stops all jobs. C makes the pages pale. The printer's own page also clears A and D, because it does not come from a PC.

</details>

### Question 30

*Hardware and Network Troubleshooting*

A RAID 5 array with four drives sounds an alarm, and one drive light is orange. Users can still open all files. Which TWO actions should the technician take? (Select TWO)

- **A.** Wait until a second drive shows an alarm
- **B.** Delete the array and create a new one
- **C.** Check that a current backup exists
- **D.** Replace the failed drive and let it rebuild
- **E.** Move the good drives to a different order

<details>
<summary>Answer</summary>

**C and D.** The array works, but it has no protection now. C protects the data if something goes wrong in the rebuild, and D brings the protection back. B deletes all files. With A, the second failure loses everything. E can make the array unreadable and repairs nothing.

</details>

---

## Where to go next

- Read the domains of your wrong answers again in the [Core 1 (220-1201) study guide](./guide.md):
  - [Mobile Devices](./guide.md#domain-1-mobile-devices-13)
  - [Networking](./guide.md#domain-2-networking-23)
  - [Hardware](./guide.md#domain-3-hardware-25)
  - [Virtualization and Cloud Computing](./guide.md#domain-4-virtualization-and-cloud-computing-11)
  - [Hardware and Network Troubleshooting](./guide.md#domain-5-hardware-and-network-troubleshooting-28)
- Learn the numbers and lists with the [cheat sheet](./cheat-sheet.md).
- Take a timed practice test on the [Core 1 (220-1201) page on Preporato](https://preporato.com/certificates/a-plus-core-1).

Found a mistake in a question? [Open an issue](https://github.com/preporato/comptia-a-plus-study-guide/issues/new?template=outdated-fact.yml) and we will repair it.

*We wrote these questions for this repo. They are not from the real exam. Not affiliated with CompTIA.*
