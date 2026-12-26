# CompTIA A+ Core 1 (220-1201) study guide

This guide explains every objective of the A+ Core 1 exam in plain English. Core 1 is the hardware half of A+: laptops, phones, networks, PCs, printers, virtual machines, and how to find the fault when one of them stops working.

Maintained by [preporato.com](https://preporato.com). Facts checked in December 2026 against CompTIA's exam objectives (220-1201, document version 4.0) and CompTIA's exam pages.

---

## Contents

- [Exam format](#exam-format)
- [How to use this guide](#how-to-use-this-guide)
- [Domain 1: Mobile Devices (13%)](#domain-1-mobile-devices-13)
- [Domain 2: Networking (23%)](#domain-2-networking-23)
- [Domain 3: Hardware (25%)](#domain-3-hardware-25)
- [Domain 4: Virtualization and Cloud Computing (11%)](#domain-4-virtualization-and-cloud-computing-11)
- [Domain 5: Hardware and Network Troubleshooting (28%)](#domain-5-hardware-and-network-troubleshooting-28)
- [Pairs that people mix up](#pairs-that-people-mix-up)
- [Tasks to do with your own hands](#tasks-to-do-with-your-own-hands)
- [6-week study plan](#6-week-study-plan)
- [Checklist before you book](#checklist-before-you-book)
- [Resources](#resources)

---

## Exam format

| | |
|---|---|
| Exam code | 220-1201 (series V15) |
| Questions | 90 at most: multiple choice, drag and drop, and performance-based |
| Time | 90 minutes |
| Passing score | 675 on a scale from 100 to 900 |
| Price in the US | $274 for one try. $359 for a voucher that includes one retake |
| Where | A Pearson VUE test center, or online at home |
| Retakes | No wait before the second try. At least 14 days before the third and each later one |
| You also need | Core 2 (220-1202) from the same series. One exam alone gives no certificate |
| Valid for | 3 years |
| On sale | Since March 25, 2025. CompTIA expects to retire this version in 2028 |

| Domain | Weight | Questions out of 90 (about) |
|---|---|---|
| 1. Mobile Devices | 13% | 12 |
| 2. Networking | 23% | 21 |
| 3. Hardware | 25% | 22 |
| 4. Virtualization and Cloud Computing | 11% | 10 |
| 5. Hardware and Network Troubleshooting | 28% | 25 |

Networking knowledge also helps in Domain 5, because one of its objectives is network faults. If you are new to networks, start there.

## How to use this guide

Each section below has the number of the official objective, so you can compare it with [CompTIA's PDF](https://lecbyo.files.cmp.optimizely.com/download/34be017cb73211ef8985a6f347fbf652). Most sections end with traps: pairs and details that are easy to get wrong.

Read a domain, then answer its [practice questions](./practice-questions.md). The numbers to learn by heart are together in the [cheat sheet](./cheat-sheet.md). For the parts that you must see and touch, the [A+ Core 1 page on Preporato](https://preporato.com/certificates/a-plus-core-1#lessons) has 34 interactive lessons, and four of them are free.

---

## Domain 1: Mobile Devices (13%)

Three objectives: what is inside a laptop, what you connect to a mobile device, and how you prepare a phone for work.

### 1.1 Replace laptop parts

A laptop has two power sources, so make both safe before you touch the board. Shut the laptop down, remove the charger, then disconnect the battery. On many new laptops the battery is inside, below the base cover.

| Part | What you must know |
|---|---|
| Battery | Lithium-ion. If it is swollen, stop using the laptop and do not charge it |
| Keyboard | One broken key cap can often be replaced alone. If many keys fail, replace the full keyboard |
| Memory | SODIMM, the short type. It goes in at an angle, then down until the clips snap. Some laptops have memory that is soldered to the board, so you cannot add more |
| Drive | An M.2 SSD held by one screw, or a 2.5-inch SATA drive in older laptops. A change from a hard drive to an SSD is the upgrade that a user notices most |
| Wireless card | A small card with two antenna wires, main and auxiliary. The antennas are in the lid, around the screen |
| Webcam and microphone | In the lid. Many webcams have a small privacy cover |
| Fingerprint reader, face camera | Biometric sign-in. Each is a separate part |
| NFC reader | Reads a card or pairs a device at a distance of a few centimeters |

To move a user to a new drive you have two options. You can clone the old drive, which copies everything, or do a clean installation and restore the files from a backup.

Traps:

- Weak Wi-Fi after a laptop repair usually means that an antenna wire is loose. The wireless card itself is often good.
- A black camera picture can be a closed privacy cover. Look at the camera before you order a part.
- A desktop memory module (DIMM) is about two times as long as a laptop module (SODIMM). They never fit each other's slot.

### 1.2 Connect accessories

| Connection | Use |
|---|---|
| USB-C | Data, charge and often a picture, through one small plug that fits both ways |
| Micro-USB, Mini-USB | Older phones, cameras and small devices |
| Lightning | iPhones up to the iPhone 14. Later iPhones have USB-C |
| Bluetooth | Headsets, speakers, keyboards, mice. You pair the device one time |
| NFC | A tap at 4 cm or less: payments, badges, fast pairing |
| Hotspot and tethering | The phone shares its mobile internet with a laptop, over Wi-Fi, Bluetooth or a USB cable |

A **port replicator** adds ports to a laptop with one plug. A **docking station** does this too, and it usually has its own power supply, so it charges the laptop and runs several monitors. Makers use the two names loosely. In a question, look at the features that it describes.

Input devices: a trackpad is the touch area below the keyboard. A track point is the small stick between the G, H and B keys. A drawing pad is a separate surface for a stylus. Some styluses are active: they have a battery and must be paired.

Traps:

- USB-C is a shape. One USB-C cable can carry a 4K picture and 100 W of power. Another one with the same plug carries only slow data and a small charge.
- NFC is too short for sound or files. In a headset it only starts the pairing, and Bluetooth carries the sound.

### 1.3 Connect and support a phone

**Mobile data.** A SIM card or an eSIM (a SIM that is built in and set by software) connects the phone to the carrier. You can switch mobile data off and keep calls on. When a user travels, check data roaming first.

**Bluetooth pairing** has a fixed order. Turn Bluetooth on, put the accessory in pairing mode, find it in the list, enter the PIN if the phone asks, then test it. If a simple device wants a PIN and the manual is lost, 0000 and 1234 are the usual ones.

**Location services** use more than one source. GPS satellites are exact, but weak inside buildings. Cell towers and Wi-Fi networks give a less exact position and also work indoors.

**Mobile device management (MDM)** is the tool a company uses to control its phones from one page. It sends settings and apps, enforces rules such as a minimum PIN length, and can lock or erase a lost phone.

| | Company phone | Private phone at work (BYOD) |
|---|---|---|
| Who owns it | The company | The employee |
| What MDM controls | The full phone | Usually only a separate work area with its own apps and data |
| When the person leaves | Erase the phone | Remove the work area. Private photos stay |

**Synchronization** keeps mail, contacts and calendar the same on each device. Many plans have a data cap, so let large files synchronize only on Wi-Fi.

---

## Domain 2: Networking (23%)

Eight objectives. The first and the sixth, port numbers and IP addresses, come back in many troubleshooting questions.

### 2.1 Ports and protocols

A port number tells a computer which service a message is for. The web server and the mail server can be on the same machine, and the port keeps their messages apart. Learn the list by the job:

| Job | Protocols and ports |
|---|---|
| Web pages | HTTP 80, HTTPS 443 |
| Mail | SMTP 25 sends. POP3 110 and IMAP 143 receive |
| Files | FTP 20 and 21, SMB 445 |
| Remote control | SSH 22, Telnet 23, RDP 3389 |
| Network services | DNS 53, DHCP 67 and 68 |
| Company directory | LDAP 389 |
| Old Windows names and sharing | NetBIOS 137 to 139 |

**TCP** makes a connection, puts the pieces in order and sends lost pieces again. It is right for web pages, mail and files, where each byte counts. **UDP** sends without a connection and never repeats anything. It is right for calls and video, where a late piece is useless, and for short requests such as DHCP.

DNS uses both: UDP for normal questions, TCP for large answers. DHCP uses only UDP.

Traps:

- With POP3 the mail usually moves to one device. With IMAP it stays on the server, so all devices show the same mailbox.
- Telnet, FTP and HTTP send everything as readable text. SSH and HTTPS are the encrypted replacements for Telnet and HTTP.
- RDP is 3389 and LDAP is 389. One digit makes the difference.

Free lesson: [Follow the message](https://preporato.com/lessons/ports-and-protocols) shows each port at work.

### 2.2 Wireless

| Band | Range | Use |
|---|---|---|
| 2.4 GHz | Longest, best through walls | Simple devices far from the access point. Crowded: only channels 1, 6 and 11 do not overlap |
| 5 GHz | Shorter | Normal choice for laptops and phones |
| 6 GHz | Shortest | Fast and nearly empty. Needs Wi-Fi 6E or later |

| Standard | Name | Bands (GHz) | Highest speed |
|---|---|---|---|
| 802.11a | | 5 | 54 Mbps |
| 802.11b | | 2.4 | 11 Mbps |
| 802.11g | | 2.4 | 54 Mbps |
| 802.11n | Wi-Fi 4 | 2.4 and 5 | 600 Mbps |
| 802.11ac | Wi-Fi 5 | 5 | 6.9 Gbps |
| 802.11ax | Wi-Fi 6, 6E | 2.4 and 5, with 6E also 6 | 9.6 Gbps |
| 802.11be | Wi-Fi 7 | 2.4, 5 and 6 | 46 Gbps |

A **channel** is a part of the band. A wide channel is faster, but it covers more of the band, so neighbors disturb it more. Use 20 MHz in the 2.4 GHz band. Wide channels of 80 or 160 MHz belong in 5 and 6 GHz.

**Regulations** are different in each country. Set the correct country in the access point, because it decides which channels and how much power are legal.

Three other radios are on the list. **Bluetooth** uses the 2.4 GHz band, usually over about 10 m. **NFC** works at 4 cm or less. **RFID** reads tags on parcels, badges and animals. A passive tag has no battery and gets its power from the reader.

### 2.3 What each server does

| Server or appliance | Its job | What the user sees when it is down |
|---|---|---|
| DNS | Changes names to IP addresses | Sites open by number but not by name |
| DHCP | Gives each device an address | New devices get 169.254.x.x and cannot connect |
| File share | Keeps shared folders | Shared folders do not open |
| Print server | Shares printers and holds the queue | Nobody can print, but the printer's own test page is good |
| Mail server | Moves mail | Mail does not arrive or go out |
| Web server | Sends web pages | The site does not open |
| Database server | Stores data for other programs | The app opens, but shows errors and no data |
| AAA server | Checks who you are, what you may do, and records it | Nobody can sign in to the Wi-Fi or the VPN |
| Syslog | Collects log messages from all devices | Nothing at first. You miss it when you look for a fault |
| NTP | Keeps all clocks correct | Sign-ins fail, and the times in the logs do not agree |
| Spam gateway | Filters mail before it reaches the mail server | More spam |
| Proxy | Gets web pages for the users, and can block or store them | No web pages, while other apps work |
| Load balancer | Divides requests between several servers | The site is down, although each server is good |
| UTM | Firewall, web filter, malware scan and more in one box | Depends on the function |

**SCADA** systems control machines in factories, power plants and water works. They are often old and hard to update, so keep them on a separate network. **IoT** devices are small connected things such as cameras, locks and thermostats. Put them on their own network too.

### 2.4 DNS, DHCP, VLAN and VPN

| DNS record | What it holds |
|---|---|
| A | The IPv4 address of a name |
| AAAA | The IPv6 address of a name |
| CNAME | An alias: this name is the same as that name |
| MX | The mail server of the domain. The lowest number is tried first |
| TXT | Text. SPF, DKIM and DMARC are stored here |

The three spam records work together:

- **SPF** is the list of servers that may send mail for the domain.
- **DKIM** adds a signature. The receiver checks it with a public key from the DNS record.
- **DMARC** says what to do with mail that fails: nothing, quarantine, or reject. It also asks for reports.

| DHCP word | Meaning |
|---|---|
| Scope | The range of addresses that the server can give |
| Lease | The time for which a device keeps its address |
| Reservation | One device always gets the same address. The server knows it by its MAC address |
| Exclusion | Addresses inside the scope that the server must not give, because a device has them as a static address |

A **VLAN** divides one switch into separate networks, for example staff, guests and phones. Devices in different VLANs need a router to talk to each other. A **VPN** is an encrypted connection through the internet, usually from home to the office.

Trap: a reservation and a static address give the same result in different places. You set a reservation on the DHCP server. You set a static address on the device.

### 2.5 Network devices

| Device | Its job |
|---|---|
| Router | Connects different networks and finds the path between them |
| Switch | Connects devices inside one network and uses MAC addresses to send data to the correct port |
| Access point | Connects Wi-Fi devices to the cable network |
| Firewall | Lets traffic through or blocks it, by rules |
| Patch panel | Ends the cables from the walls in one neat place. It has no electronics |
| Cable modem | Internet over TV coaxial cable |
| DSL modem | Internet over the telephone line |
| ONT | Changes the light of a fiber line into Ethernet |
| Network card (NIC) | Connects one computer. Each NIC has a MAC address from the factory |

An **unmanaged** switch works when you plug it in and has no settings. A **managed** switch has a settings page, so you can make VLANs, watch each port and switch it off.

**Power over Ethernet (PoE)** sends power and data through one network cable. It is useful for cameras, phones and access points on a ceiling. The power comes from a PoE switch, or from an injector that you put between a normal switch and the device.

| Standard | Name | Power at the port |
|---|---|---|
| 802.3af | PoE | 15.4 W |
| 802.3at | PoE+ | 30 W |
| 802.3bt | PoE++ | 60 W or 90 W |

Trap: an access point that starts but has no radio, or restarts again and again, may get too little power. Compare its label with the standard of the switch.

### 2.6 Set up a small network

| Address type | Range | Meaning |
|---|---|---|
| Private | 10.0.0.0 to 10.255.255.255 | Only inside a network |
| Private | 172.16.0.0 to 172.31.255.255 | Only inside a network |
| Private | 192.168.0.0 to 192.168.255.255 | Only inside a network. Most homes use it |
| APIPA | 169.254.0.0 to 169.254.255.255 | The device got no answer from DHCP and gave itself an address |
| Loopback | 127.0.0.1 | This device itself |
| Public | All others | Used on the internet. The provider gives it to your router |

A device needs four settings:

1. **IP address:** its own number in the network.
2. **Subnet mask:** which part of the address is the network. With 255.255.255.0, the first three numbers are the network and must be the same on all local devices.
3. **Gateway:** the address of the router. Without it, local devices work and the internet does not.
4. **DNS server:** without it, addresses work and names do not.

With **dynamic** addressing, DHCP fills in all four. Use a **static** address for things that others must find each day, such as a server or a printer.

**IPv6** addresses have 128 bits, written as eight groups of hexadecimal digits. You can leave out zeros at the start of a group, and replace one row of zero groups with `::`. You can use `::` only one time in an address. Addresses that start with fe80 are link-local: they work only on the local network.

### 2.7 Internet connections and network types

| Connection | Strong point | Weak point |
|---|---|---|
| Fiber | Fastest, short delay, fast upload | Not available everywhere |
| Cable | Fast, uses the TV line | Upload is slower. Neighbors share the line |
| DSL | Uses the telephone line that is already there | Slow, and slower when you are far from the provider's building |
| Cellular | Works almost everywhere, also as a backup | Data limits, speed depends on the signal |
| WISP | Good for the country: a radio link from a mast to your roof | Needs a free line of sight |
| Satellite | Works where nothing else does | Long delay with high satellites, about 600 ms. Rain and trees disturb it |

| Network | Size |
|---|---|
| PAN | Around one person: phone, watch, headset |
| LAN | One building |
| WLAN | A LAN without cables |
| MAN | A city or a campus |
| WAN | Countries. The internet is the largest one |
| SAN | A special fast network between servers and storage |

### 2.8 Network tools

| Tool | Use it to |
|---|---|
| Cable stripper | Remove the outer jacket |
| Crimper | Press the RJ45 plug onto the cable |
| Punchdown tool | Push wires into a patch panel or a wall socket |
| Cable tester | Check that all eight wires connect and are in the correct order |
| Toner probe | Find one cable in a bundle: one part sends a tone, the other part hears it |
| Loopback plug | Test a network port by sending its signal back to it |
| Wi-Fi analyzer | See the networks, channels and signal strength around you |
| Network tap | Copy the traffic of a cable, so that a second device can examine it |

Trap: a crimper is for plugs, and a punchdown tool is for panels and sockets. Questions like to offer both.

---

## Domain 3: Hardware (25%)

Eight objectives, from the screen to the printer. This domain has the most things to learn by heart.

### 3.1 Displays

| Type | How it makes the picture | Best for |
|---|---|---|
| IPS (LCD) | Backlight and crystals | Correct color, and the same picture from the side |
| TN (LCD) | Backlight and crystals | Low price and high refresh rates. The color changes when you look from the side |
| VA (LCD) | Backlight and crystals | The best contrast of the three LCD types |
| Mini-LED | An LCD with many small lights behind it, in zones | Bright pictures. Dark areas are almost black |
| OLED | Each pixel makes its own light | Perfect black. A fixed picture can burn in |

**Resolution** is the number of pixels, for example 1920 × 1080. **Pixel density** is pixels per inch, so a small screen with the same resolution looks sharper. **Refresh rate** is the number of pictures per second, in hertz. **Color gamut** is the range of colors that the screen can show.

The **digitizer** is the layer that feels your finger or stylus. An **inverter** makes high-voltage AC for the lamp of old LCD screens. New screens have LEDs and need no inverter.

Trap: an old laptop screen that is very dark, but shows a weak picture when you hold a flashlight to it, has a bad backlight or inverter. The panel still works.

### 3.2 Cables and connectors

**Copper network cable.** All categories below use the RJ45 plug. The normal limit is 100 m.

| Category | Speed |
|---|---|
| Cat 5 | 100 Mbps |
| Cat 5e | 1 Gbps |
| Cat 6 | 1 Gbps, or 10 Gbps on short runs (up to 55 m) |
| Cat 6a | 10 Gbps |
| Cat 8 | 40 Gbps, up to 30 m |

T568A and T568B are two orders for the eight wires. They have the same speed. Use the same one at both ends. T568B starts with white-orange, orange.

| Special cable | Where |
|---|---|
| UTP (no shield) | Normal offices |
| STP (shield) | Near motors, elevators and other sources of noise |
| Plenum | Above ceilings where air moves, because it gives little smoke in a fire |
| Direct burial | In the ground without a pipe |
| Coaxial | TV and cable internet, with an F-type connector |

**Fiber.** Single-mode has a very thin core (9 µm) and goes many kilometers. Multimode has a wider core (50 µm) and is for distances inside a building. The connectors are **LC** (small, two together), **SC** (square, push and pull) and **ST** (round, push and turn).

**Video cables.**

| Cable | Signal | Sound |
|---|---|---|
| HDMI | Digital | Yes |
| DisplayPort | Digital | Yes |
| USB-C, Thunderbolt | Digital, if the port and the cable support it | Yes |
| DVI | Digital, analog or both, depending on the type | No |
| VGA | Analog | No |

**Other cables.** USB 2.0 has 480 Mbps and USB 3.0 has 5 Gbps. Thunderbolt 4 has 40 Gbps and uses the USB-C shape with a lightning symbol. SATA is for drives inside the PC, and eSATA is for drives outside. Molex gives power to old drives and fans. DB9 is the serial plug of cash registers and network equipment. RJ11 is the telephone plug.

Trap: a simple adapter from HDMI to VGA is not enough. HDMI is digital and VGA is analog, so you need an active converter.

### 3.3 Memory

| Generation | Voltage | Pins, desktop module | Pins, laptop module |
|---|---|---|---|
| DDR3 | 1.5 V | 240 | 204 |
| DDR4 | 1.2 V | 288 | 260 |
| DDR5 | 1.1 V | 288 | 262 |

The notch is in a different place in each generation, so a DDR4 module does not go into a DDR5 slot. Never use force.

**ECC** memory finds and repairs an error of one bit. Servers use it, and the board and the processor must support it. Do not mix it with normal memory.

**Channels.** Two equal modules in the correct two slots work at the same time, and this makes the path to the processor two times as wide. On most boards with four slots, the first pair goes into the second and the fourth slot from the processor (A2 and B2). The board manual is always right.

Free lesson: [The PC that does not start](https://preporato.com/lessons/pc-does-not-start) shows what a loose module does.

### 3.4 Storage

| Drive | Connection | Speed (about) |
|---|---|---|
| Hard drive, 3.5 or 2.5 inch | SATA | 100 to 250 MB/s |
| SATA SSD, 2.5 inch | SATA | 550 MB/s |
| M.2 SSD | SATA **or** NVMe | 550 MB/s, or up to several thousand MB/s with NVMe |
| mSATA SSD | SATA | 550 MB/s. Small, for older laptops |
| SAS drive | SAS | 12 Gbps connection, for servers |

Hard drives turn at 5,400 or 7,200 rpm in normal PCs, and at 10,000 or 15,000 in servers. More speed gives a shorter wait, more noise and more heat.

M.2 is the shape, and NVMe is the language over PCIe. An M.2 slot can accept SATA, NVMe or both, so read the board manual before you buy. The number 2280 means 22 mm wide and 80 mm long.

| RAID | Fewest drives | Drives that can fail | Space you can use |
|---|---|---|---|
| 0 (stripe) | 2 | None | All |
| 1 (mirror) | 2 | 1 | Half |
| 5 (parity) | 3 | 1 | All minus one drive |
| 6 (double parity) | 4 | 2 | All minus two drives |
| 10 (mirrors, then stripe) | 4 | 1 in each mirror | Half |

Example: four drives of 2 TB give 8 TB in RAID 0, 6 TB in RAID 5, 4 TB in RAID 6 and 4 TB in RAID 10.

Traps:

- RAID is no backup. If a user deletes a file, all copies are gone at once.
- RAID 0 has no protection. One dead drive takes all the data with it.
- A SATA drive works on a SAS controller. A SAS drive does not work on a SATA port.

Free lesson: in [Pull a disk, lose nothing](https://preporato.com/lessons/raid-levels) you remove drives and see what survives.

### 3.5 Motherboards, processors and cards

| Board | Size |
|---|---|
| ATX | 305 × 244 mm |
| microATX | 244 × 244 mm |
| Mini-ITX | 170 × 170 mm, with one card slot |

A small board fits into a large case. A large board does not fit into a small case.

**Processor.** The socket must match. Intel and AMD have different sockets, and each maker also changes them over the years. A matching socket is not always enough: an old board can need a BIOS update for a new processor. Servers can have two or more sockets.

x86 is the 32-bit design and can use about 4 GB of memory. x64 is the 64-bit version, in almost all PCs today. ARM is a different design that uses little power, in phones, tablets and some laptops. Programs for x64 do not run directly on ARM.

**Cards.**

| Card | Reason to add it |
|---|---|
| Video card | Games, 3-D work, more monitors |
| Sound card | Better or more sound connections |
| Capture card | Record video from a camera or a game console |
| Network card | Faster network, a second port, or a replacement for a dead one |

A PCIe card works in a slot of its own size or a longer one. An x1 card fits into an x16 slot. A large video card needs extra power cables from the power supply, and the monitor cable must go into the card.

**Cooling.** A heat sink takes the heat from the processor and a fan removes it. Thermal paste fills the tiny gaps between them: a drop as large as a pea is sufficient. Thermal pads do the same job for flat parts such as SSDs. A liquid cooler moves the heat to a radiator.

**BIOS and UEFI settings.** UEFI is the modern version of the BIOS.

| Setting | What it does |
|---|---|
| Boot order | Which drive the PC starts from |
| Secure Boot | Starts only software with a trusted signature |
| TPM | A chip that keeps encryption keys. BitLocker and Windows 11 use it |
| USB permissions | Switches USB ports off, so nobody can start from a stick or copy files |
| Boot password | Asked at each start |
| BIOS password | Asked before a change of the settings |
| Fan and temperature | Shows the temperature and controls the fans |
| Virtualization | Must be on before the PC can run virtual machines |

A **TPM** belongs to one computer. A **hardware security module (HSM)** is a separate device that keeps keys for servers and networks.

Trap: a wrong date and time after each start means that the small battery on the board (CR2032) is empty.

### 3.6 Power supplies

The power supply changes the AC from the wall into three DC voltages:

| Voltage | Wire | Used by |
|---|---|---|
| 3.3 V | Orange | Chips and memory on the board |
| 5 V | Red | USB, parts of the drives |
| 12 V | Yellow | Processor, video card, fans, motors |

Black wires are ground. The input is 110 to 120 V in North America and 220 to 240 V in most other countries. Many supplies change by themselves. Some old ones have a red switch, and a supply that is set to 115 V in a 230 V country is destroyed at once.

| Connector | For |
|---|---|
| 20+4 pin | The motherboard. The 4 extra pins are for boards with 24 pins |
| 4+4 pin | The processor |
| 6 pin, 6+2 pin | The video card: up to 75 W and 150 W |
| SATA power | SSDs and hard drives |
| Molex | Old drives and fans |

**Watts.** Add the needs of all parts and leave a reserve. **Efficiency** marks such as 80 PLUS Gold tell you how little power is lost as heat. A **modular** supply lets you connect only the cables that you use. A **redundant** supply has two units, so a server continues when one fails.

Trap: the plugs for the processor and for the video card both have 8 pins, but their wires are different. Read the label on the plug.

Never open a power supply. Its parts can hold a dangerous voltage after you pull the cord.

### 3.7 Set up an office printer

Think about the place first: a flat, stable table, free air, near power and network, and out of the way when pages are private. Remove all tape and transport locks.

- **Driver.** It must match the printer and the system (32-bit or 64-bit, Windows or macOS). PCL is quick and good for office text. PostScript is exact and good for graphics and design.
- **Connection.** USB for one PC, Ethernet for an office, Wi-Fi where no cable goes.
- **Sharing.** A shared printer needs its host PC to be on. A print server is always on and holds the queue for all users.
- **Settings.** Duplex prints on both sides. Orientation is portrait or landscape. Tray settings tell the printer which paper is where. Draft quality saves toner.
- **Scan to** email, to a shared folder (SMB) or to a cloud service. The automatic document feeder (ADF) takes a stack. The flatbed is for books and photos.
- **Security.** With secured print, the job waits until the owner enters a PIN or shows a badge at the printer. Audit logs show who printed what.
- **Firmware.** Update it, because a printer is a small computer on your network.

Trap: pages full of strange characters mean the wrong driver, for example PostScript data on a PCL printer.

### 3.8 Printer maintenance

| Printer | How it prints | Maintenance |
|---|---|---|
| Laser | Toner powder, melted onto the paper by heat | Replace toner, use the maintenance kit (fuser and rollers), calibrate, clean |
| Inkjet | Small drops of ink | Clean the print heads, replace cartridges, calibrate, remove jams |
| Thermal | Heat on special paper, no ink | Replace the paper, clean the heating element, remove dust |
| Impact | Pins hit a ribbon | Replace the ribbon, the print head and the paper |

A laser printer writes with light on a drum. The light changes the charge, toner sticks to those places, the paper takes the toner, and the fuser melts it. Old study notes ask for seven named steps of this process. The current objectives list only the maintenance, but the process explains most print faults.

Traps:

- The fuser stays very hot after you switch the printer off. Wait before you touch it.
- After a maintenance kit, reset the page counter, or the printer asks for the kit again.
- Only an impact printer can print on multipart forms, because the pins press through all the copies.
- Thermal receipts become dark in heat and pale with time. Copy them if you must keep them.

Free lesson: [Inside a laser printer](https://preporato.com/lessons/laser-printer) follows one page through the machine.

---

## Domain 4: Virtualization and Cloud Computing (11%)

Only two objectives, so this is the smallest domain. It is mostly definitions, and you can learn it in a weekend.

### 4.1 Virtual machines

A **virtual machine (VM)** is a complete computer made of software, with its own operating system. A **hypervisor** is the program that runs it.

| | Type 1 | Type 2 |
|---|---|---|
| Runs on | The hardware itself | A normal operating system, like an app |
| Used in | Data centers | Your own PC, for tests |

People use VMs for these reasons:

- **Sandbox:** open a suspicious file in a VM, and the real PC stays safe.
- **Test and development:** make a snapshot, try something, go back.
- **Old software:** run an old system that a program still needs.
- **Another platform:** run Windows software on a Mac.

A **container** holds one application and its files, and it uses the kernel of the host. It is smaller than a VM and starts in seconds. **VDI** (virtual desktop infrastructure) runs the full desktops of the users on servers. A user sees the same desktop from each device, and the data never leaves the data center.

Before you start, check the needs. The processor must support virtualization, and it must be on in the BIOS. The host needs enough memory and storage for itself and all VMs. Each VM needs its own updates and its own protection, like a real PC.

Trap: a host with 16 GB of memory cannot run four VMs of 4 GB well, because the host needs memory too.

### 4.2 Cloud computing

| Model | You get | You manage | Example |
|---|---|---|---|
| SaaS | A finished app | Your data and users | Web mail |
| PaaS | A place to run your own app | Your app and data | A platform for web apps |
| IaaS | Virtual servers, storage, networks | Everything from the operating system up | A rented virtual server |

| Cloud | Who uses it |
|---|---|
| Public | Everyone who pays. The provider owns it |
| Private | One organization. It can be in its own building or at a provider |
| Community | Several organizations with the same needs, such as hospitals |
| Hybrid | A mix, for example private for patient data and public for the website |

| Word | Meaning |
|---|---|
| Elasticity | Resources grow and shrink with the demand |
| Metered use | You pay for what you use |
| Ingress, egress | Data that goes in, data that goes out. Providers often charge for egress |
| Shared, dedicated | You share the hardware with other customers, or you have it alone |
| Multitenancy | Many customers use the same system, and each sees only its own data |
| Availability | The service stays up, usually because it runs in more than one place |
| File synchronization | The same files on all your devices |

Trap: ask who looks after the operating system. If it is you, the answer is IaaS. If you only bring your code, it is PaaS. If you only sign in, it is SaaS.

---

## Domain 5: Hardware and Network Troubleshooting (28%)

This is the largest domain. CompTIA's document still prints the six-step troubleshooting method, but it says that the method itself is not tested. The exam gives you symptoms and asks for the cause or the best next step.

Two habits answer many of these questions. Check the simple and cheap thing first. And protect the data before you repair the machine.

### 5.1 Motherboard, memory, processor and power

| Symptom | Usual cause | First action |
|---|---|---|
| No light, no fan | No power: socket, cord, power supply | Test the socket and the cord, then the supply |
| Fans turn, the screen is black, beeps | Memory or video card is loose or bad | Read the beep code in the manual, seat the parts again |
| Shuts down after some minutes | Heat: dust, dead fan, dry thermal paste | Look at the temperature, clean it |
| Slow, and the fan is loud | The processor protects itself from heat | The same |
| Shuts down when a game starts | The power supply is too weak or old | Compare its watts with the parts |
| Apps crash at random, blue screens with different codes | Bad memory | Run a memory test, try one module at a time |
| Burning smell | A part is failing | Pull the cord at once |
| Round tops on small cans on the board | Swollen capacitors | Replace the board |
| Date and time are wrong after each start | Empty battery on the board | Replace the CR2032 battery |
| Grinding or rattling | A fan, or a hard drive | Find the part by its sound. If it is the drive, make a backup now |

The **power-on self-test (POST)** checks the main parts before the system starts. When it finds a fault, it beeps or shows a code. The codes are different for each maker, so you need the manual.

A **crash screen** is different for each system. Windows shows a stop code. A Mac restarts and shows a message about a problem.

### 5.2 Drives and RAID

| Symptom | What it means | What to do |
|---|---|---|
| Clicking or grinding | A mechanical fault in a hard drive | Copy the important data now, then replace the drive |
| S.M.A.R.T. warning | The drive itself says that it will fail | The same |
| "Bootable device not found" | Wrong boot order, a USB stick in the PC, a loose cable or a dead drive | Remove the stick, look in the BIOS |
| Files open slowly, reads and writes take long | The drive is failing or almost full | Check its health and its free space |
| Low IOPS | The drive does too few reads and writes per second for the work | Move the work to an SSD |
| A new drive does not appear in Windows | It has no partition or letter yet | Open Disk Management |
| RAID beeps, one orange light | One drive failed and the array works without protection | Replace that drive soon and let it rebuild |
| Array missing | The controller, a cable, or too many dead drives | Check the controller and the cables before you change a drive |

Trap: in a RAID 5 with one failed drive, all files still open. Many users notice nothing. The next failure loses everything, so act on the first alarm.

### 5.3 Screens and projectors

One test saves much time: open the menu of the monitor itself. The monitor makes this menu without the PC. If the menu looks good, the fault is in the cable, the PC or a setting. If the menu has the same fault, the monitor is bad.

| Symptom | Usual cause |
|---|---|
| "No signal" | Wrong input source, or the cable is out |
| Flashing picture, wrong color | A loose or damaged cable. With VGA, a bent pin removes one color |
| Old picture stays on the screen | Burn-in |
| One black point | A dead pixel |
| Picture too large, or circles look like eggs | Wrong resolution. Use the recommended one |
| Dim projector | Old lamp |
| No light in the projector | Dead lamp |
| Projector stops after some minutes | Heat: clean the air filter |
| Fuzzy projector picture | Turn the focus ring |
| Picture wide at the top | The projector is not straight. Move it, or use keystone correction |
| No sound from the monitor or projector | The PC sends the sound to a different output |

### 5.4 Phones and laptops

| Symptom | What to do |
|---|---|
| Battery is empty too soon | Look at the battery health and at the apps that use it. Replace an old battery |
| Swollen battery: the screen lifts, the case has a gap | Switch the device off. Do not charge, press or pierce it. Give it to a specialist |
| Does not charge | Try a different cable and charger, then clean the port with a soft tool that is not metal |
| Liquid damage | Switch it off, do not charge it, let it dry. No rice and no heat |
| Broken glass, but touch works | Replace the screen before pieces come off |
| Touch does nothing in one area | The digitizer. It usually comes together with the screen |
| The pointer moves alone | Dirt on the touchpad or the screen, or it needs calibration |
| Stylus does nothing | The battery is empty, the pairing is lost, or this screen does not support it |
| Too hot | Remove the case, close heavy apps, keep it out of the sun |
| No new apps | Free storage, or a rule from the company (MDM) |
| Slow, many ads, high data use | Malware |
| Poor connection | Airplane mode, the case, a damaged antenna, or a weak place |

### 5.5 Networks

| Symptom | Usual cause | What to do |
|---|---|---|
| Address 169.254.x.x, "limited connectivity" | No answer from DHCP | Check the cable, the switch and the DHCP server |
| Local devices work, no internet | Wrong gateway, or the provider has a fault | Ping the gateway, then an outside address |
| Addresses work, names do not | DNS | Check the DNS server setting |
| Wi-Fi drops in one room | Weak signal or interference | Move the access point, change the channel or the band |
| Wi-Fi stops when lunch is heated | A microwave oven disturbs 2.4 GHz | Use 5 GHz |
| Slow on one cable | A damaged wire: the port falls back to 100 Mbps | Test or replace the cable |
| Port light goes on and off (port flapping) | Bad cable or plug, bad port | Replace the cable, then try a different port |
| Calls sound broken | Jitter, lost packets, a full line | Give voice priority (QoS), use a cable |
| Long wait before each answer (latency) | Distance, satellite, a full line | Test at a quiet time, compare |
| Sign-in to the network fails | Wrong password, expired account, or the AAA server | Try a second user to see if it is one person or all |

**Latency** is the delay. **Jitter** is a delay that changes all the time. Speech needs an even flow, so jitter hurts a call more than a steady delay does.

### 5.6 Printers

| What you see | Usual cause |
|---|---|
| Line down the page, in the direction of the paper | Scratched drum or dirty glass (laser), dirty print head (inkjet) |
| Mark repeats at the same distance | A damaged roller or drum. The distance tells you which one |
| Pale pages | Toner or ink is almost empty |
| Small spots everywhere | Toner leaks: clean the printer, check the cartridge |
| Double picture, a pale copy lower on the page | Drum or fuser |
| Toner comes off when you touch it | The fuser is too cold or defective |
| Strange characters | Wrong driver |
| Paper jams, paper does not feed | Worn pickup roller, wet or wrong paper |
| Several sheets at once | Worn separation pad, or sheets that stick together |
| Jobs wait and nothing prints | Restart the Print Spooler service and clear the queue |
| Wrong direction on the page | Orientation in the app does not match the driver |
| Tray not recognized | Push the tray in, set the paper size, check the switch |
| Staples or holes fail | Staple jam, or the box for the punched paper is full |
| Grinding noise | Paper or an object in the gears |
| Printer not found | Wrong IP address, or the cable or Wi-Fi is down |

Trap: print the printer's own test page. If it is good, the printer is good, and the fault is in the PC, the driver or the network.

---

## Pairs that people mix up

| This | And this |
|---|---|
| SODIMM: laptop memory | DIMM: desktop memory |
| M.2: a shape | NVMe: a fast way to talk to the drive |
| USB-C: a shape | Thunderbolt: a speed and a set of functions in that shape |
| Router: connects networks | Switch: connects devices in one network |
| POP3: moves mail to one device | IMAP: keeps mail on the server |
| Reservation: set on the DHCP server | Static address: set on the device |
| 169.254: DHCP failed | 192.168: a normal private address |
| RAID 5: one drive can fail | RAID 6: two drives can fail |
| TPM: a chip in one PC | HSM: a separate device for keys |
| VM: has its own operating system | Container: uses the kernel of the host |
| Type 1: on the hardware | Type 2: on an operating system |
| Latency: delay | Jitter: delay that changes |
| Crimper: puts plugs on cables | Punchdown tool: puts wires into panels |
| Inverter: power for an old backlight | Digitizer: feels your touch |

## Tasks to do with your own hands

Performance-based questions ask you to do something on the screen. Reading prepares you badly for them, so do each task below at least one time, with real parts or a simulation.

- Put memory into the correct slots for two channels, and connect the 24-pin and the processor power plug.
- Choose a board, processor, memory, cooler and power supply that fit together.
- Put the wires of a T568B plug in order.
- Match each protocol to its port, and say TCP or UDP.
- Give a PC a static address, mask, gateway and DNS server.
- Choose Wi-Fi channels for three access points on the same floor.
- Choose the RAID level for a list of needs.
- Look at eight bad printed pages and name the part.
- Find the reason why a PC has no internet, from the output of `ipconfig` and `ping`.

## 6-week study plan

This plan needs about eight hours a week. There is a slower 10-week version in [our article on the Core 1 objectives](https://preporato.com/blog/comptia-a-plus-core-1-220-1201-certification-complete-guide-2026).

| Week | Study | Then do |
|---|---|---|
| 1 | 3.3 to 3.6: memory, drives, boards, power | Open an old PC, or build one in a simulation |
| 2 | 5.1 and 5.2: PC and drive faults. 3.1, 3.2 and 5.3: screens and cables | Learn the RAID table by heart |
| 3 | 2.1 to 2.4: ports, Wi-Fi, servers, DNS and DHCP | Write the port list from memory each morning |
| 4 | 2.5 to 2.8 and 5.5: devices, addresses, tools, network faults | Read the settings page of your own router |
| 5 | Domain 1 and 5.4: laptops and phones. 3.7, 3.8 and 5.6: printers | Answer the [30 practice questions](./practice-questions.md) here |
| 6 | Domain 4, then your weakest domain | Take full practice tests with a timer |

## Checklist before you book

- [ ] I can write the ports of all protocols in 2.1 without help.
- [ ] I can say the bands of 802.11a, b, g, n, ac, ax and be.
- [ ] I can say how many drives can fail in RAID 0, 1, 5, 6 and 10.
- [ ] I know what an address from 169.254, 10, 172.16 and 192.168 means.
- [ ] I know which part of a printer makes which mark.
- [ ] I can choose between SaaS, PaaS and IaaS from a short story.
- [ ] I pass timed practice tests with 80% or more, two times in a row.

The last point is our advice. CompTIA's scale goes from 100 to 900, so a score of 675 is not 75% of the questions.

## Resources

- [CompTIA's A+ page](https://www.comptia.org/en-us/certifications/a/core-1-and-2-v15/) and the [official Core 1 objectives (PDF)](https://lecbyo.files.cmp.optimizely.com/download/34be017cb73211ef8985a6f347fbf652)
- [Core 1 cheat sheet](./cheat-sheet.md) and [30 practice questions](./practice-questions.md) in this repo
- Pages with pictures and a quiz: [port numbers](https://preporato.com/blog/comptia-a-plus-port-numbers-cheat-sheet-2026), [Wi-Fi standards](https://preporato.com/blog/comptia-a-plus-wifi-standards-802-11), [cables and connectors](https://preporato.com/blog/comptia-a-plus-cables-and-connectors)
- [A+ Core 1 on Preporato](https://preporato.com/certificates/a-plus-core-1): free sample questions, timed practice tests (paid) and the 34 interactive lessons (4 free, the others with Preporato Pro)
- The second exam: [Core 2 study guide](../core-2/guide.md)

---

*Not affiliated with CompTIA. CompTIA and A+ are trademarks of CompTIA, Inc.*
