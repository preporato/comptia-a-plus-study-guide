# CompTIA A+ Core 1 (220-1201) cheat sheet

The numbers and lists of Core 1 to learn by heart. The reasons behind them are in the [study guide](./guide.md). Print this page, cover the right side, and say the answers aloud.

## Exam

90 questions at most, 90 minutes, pass at 675 of 900. Domains: mobile 13%, networking 23%, hardware 25%, virtualization and cloud 11%, troubleshooting 28%.

## Ports

```text
20, 21   FTP        TCP    files (21 commands, 20 data)
22       SSH        TCP    remote commands, encrypted
23       Telnet     TCP    remote commands, readable by anyone
25       SMTP       TCP    sends mail
53       DNS        both   names to addresses
67, 68   DHCP       UDP    gives addresses (server 67, client 68)
80       HTTP       TCP    web pages
110      POP3       TCP    receives mail, usually to one device
137-139  NetBIOS    both   old Windows names and sharing
143      IMAP       TCP    receives mail, stays on the server
389      LDAP       TCP    company directory
443      HTTPS      TCP    web pages, encrypted
445      SMB/CIFS   TCP    shared folders
3389     RDP        TCP    remote desktop
```

The full page with a quiz: [A+ port numbers](https://preporato.com/blog/comptia-a-plus-port-numbers-cheat-sheet-2026).

## Wi-Fi

```text
802.11b            2.4 GHz         11 Mbps
802.11a            5 GHz           54 Mbps
802.11g            2.4 GHz         54 Mbps
802.11n   Wi-Fi 4  2.4, 5 GHz      600 Mbps
802.11ac  Wi-Fi 5  5 GHz           6.9 Gbps
802.11ax  Wi-Fi 6  2.4, 5 GHz      9.6 Gbps   (Wi-Fi 6E adds 6 GHz)
802.11be  Wi-Fi 7  2.4, 5, 6 GHz   46 Gbps
```

- Channels 1, 6 and 11 do not overlap at 2.4 GHz.
- Bluetooth: 2.4 GHz, often 10 m. NFC: 4 cm or less.

## IP addresses

```text
10.0.0.0      to 10.255.255.255     private
172.16.0.0    to 172.31.255.255     private
192.168.0.0   to 192.168.255.255    private
169.254.x.x                         no answer from DHCP (APIPA)
127.0.0.1                           this device
fe80::                              IPv6 link-local
```

- IPv4 has 32 bits, IPv6 has 128 bits. `::` can be in an address only once.

## DNS records and spam checks

- A = IPv4. AAAA = IPv6. CNAME = alias. MX = mail server. TXT = text.
- SPF = who may send. DKIM = signature. DMARC = what to do with mail that fails.

## Power over Ethernet

802.3af 15.4 W, 802.3at 30 W, 802.3bt 60 or 90 W.

## Network cable

```text
Cat 5    100 Mbps
Cat 5e   1 Gbps
Cat 6    1 Gbps (10 Gbps up to 55 m)
Cat 6a   10 Gbps
Cat 8    40 Gbps (30 m)

Pin      1           2       3           4     5           6       7           8
T568A    wh-green    green   wh-orange   blue  wh-blue     orange  wh-brown    brown
T568B    wh-orange   orange  wh-green    blue  wh-blue     green   wh-brown    brown
```

- Copper limit: 100 m for each run.
- Fiber: single-mode 9 µm, long distance. Multimode 50 µm, short distance. Plugs LC, SC, ST.

All plugs with pictures: [cables and connectors](https://preporato.com/blog/comptia-a-plus-cables-and-connectors).

## USB and Thunderbolt

USB 2.0 480 Mbps, USB 3.0 5 Gbps, Thunderbolt 4 40 Gbps, Thunderbolt 5 80 Gbps.

## Memory

```text
        voltage   DIMM pins   SODIMM pins
DDR3    1.5 V     240         204
DDR4    1.2 V     288         260
DDR5    1.1 V     288         262
```

## RAID

```text
level   fewest drives   can fail          usable space
0       2               none              all
1       2               1                 half
5       3               1                 all minus 1 drive
6       4               2                 all minus 2 drives
10      4               1 per mirror      half
```

## Drives

- SATA SSD about 550 MB/s. NVMe up to several thousand MB/s. SAS 12 Gbps.
- Spindle speeds: 5,400, 7,200, 10,000 and 15,000 rpm.
- M.2 2280 = 22 mm wide, 80 mm long.

## Boards and power

- ATX 305 × 244 mm, microATX 244 × 244 mm, Mini-ITX 170 × 170 mm.
- Orange 3.3 V, red 5 V, yellow 12 V, black ground.
- 20+4 pin board, 4+4 pin processor, 6 pin 75 W and 6+2 pin 150 W video card. The PCIe slot gives 75 W.
- Board battery: CR2032, 3 V.

## Laser printer faults

- Line down the page: drum or dirty glass.
- Mark at equal distances: roller or drum.
- Toner comes off: fuser.
- Pale: toner is almost empty.
- Strange characters: driver.
- Several sheets at once: separation pad.

## Cloud

- SaaS = finished app. PaaS = you bring the code. IaaS = you look after the operating system.
- Type 1 hypervisor = on the hardware. Type 2 = on an operating system.

---

Test yourself with the [30 Core 1 questions](./practice-questions.md). The second exam has its own [Core 2 cheat sheet](../core-2/cheat-sheet.md).

*Maintained by [preporato.com](https://preporato.com). Not affiliated with CompTIA.*
