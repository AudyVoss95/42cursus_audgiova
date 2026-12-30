*This project has been created as part of the 42 curriculum by audgiova.*

# Born2beRoot

## Description

**Born2beRoot** is a System Administration project from the 42 curriculum designed to introduce virtualization and Linux server security fundamentals.

The goal is to set up and configure a secure virtual machine running **Debian** (with no graphical interface), strictly following system hardening rules: encrypted partitioning with **LVM**, **AppArmor** enabled, restricted **SSH** access, **UFW** firewall rules, strict **sudo** and password policies, and an automated system monitoring script (`monitoring.sh`) executed via **cron**.

## Project Description

### Operating System Choice: Debian vs. Rocky Linux

For this project, **Debian** was chosen over **Rocky Linux**.

* **Debian**
  * *Advantages:* Very stable, lightweight installation without a graphical interface, massive package repository via `apt`, extensive community documentation, and straightforward security tooling (`AppArmor` and `UFW`).
  * *Disadvantages:* Default repositories often carry older package versions compared to rolling-release distros, and it is less commonly used as the default in Red Hat-centric enterprise environments.
* **Rocky Linux**
  * *Advantages:* Binary-compatible with Red Hat Enterprise Linux (RHEL), long-term enterprise stability, and native support for `SELinux` and `firewalld`.
  * *Disadvantages:* Slightly heavier footprint and steeper learning curve for initial `SELinux` and `firewalld` configuration compared to Debian's defaults.

### Main Design Choices

* **Partitioning:** Encrypted **LVM** (Logical Volume Manager) partitioning with separated logical volumes (`/`, `/home`, `/var`, `/srv`, `/tmp`, `/var/log`, and `swap`) to isolate system logs/data and allow flexible resizing.
* **Security Policies:**
  * Strong password policy via **PAM** (`pam_pwquality.so`: minimum length, uppercase, lowercase via `lcredit=-1`, digit, max consecutive/user restrictions) and expiration rules via `/etc/login.defs` and `chage` (min 2 days, max 30 days, warning 7 days).
  * Strict **sudo** policy (limited retry attempts, custom error message, PTY required, restricted `secure_path`, and command I/O logging under `/var/log/sudo/`).
  * **AppArmor** enabled in enforcing mode to confine system services.
* **User Management:** Non-root user (`audgiova`) added to the `sudo` and `user42` groups; root login over SSH disabled (`PermitRootLogin no`).
* **Services Installed:** Only essential services are active — `ssh` (listening on port `4242`), `ufw` (allowing only port `4242`), `cron` (running `monitoring.sh` at `@reboot` and every 10 minutes), and `AppArmor`.

### Technical Comparisons

| Comparison | Option A | Option B |
| :--- | :--- | :--- |
| **Debian vs. Rocky Linux** | **Debian:** lightweight, `apt`, `AppArmor`/`UFW`, great community docs; older packages in stable branch. | **Rocky Linux:** RHEL-compatible, `dnf`, `SELinux`/`firewalld`, strong enterprise focus; slightly steeper security configuration curve. |
| **AppArmor vs. SELinux** | **AppArmor:** path-based access control profiles, easier to read, configure, and troubleshoot (default on Debian). | **SELinux:** label-based Mandatory Access Control (MAC), very granular and powerful, but more complex to manage (default on Rocky Linux). |
| **UFW vs. firewalld** | **UFW:** simple, stateless-feeling CLI frontend for firewall rules (e.g., `ufw allow 4242`), ideal for straightforward servers. | **firewalld:** zone-based dynamic firewall management with runtime/permanent rule sets, better suited for complex multi-zone networks. |
| **VirtualBox vs. UTM** | **VirtualBox:** mature x86_64 virtualization, easy snapshot management, widely supported across Linux/Windows hosts, native `.vdi` disk format. | **UTM:** built on QEMU, lightweight and ideal for Apple Silicon (macOS) hosts, though less standardized in x86_64 42 lab environments. |
---

## Instructions

### 1. Generate the VM Signature (`signature.txt`)

Before submitting to Vogsphere, ensure the virtual machine is **completely powered off** (`sudo poweroff`), then generate the SHA-1 hash of the `.vdi` disk file on the host machine:

```bash
cd ~/VirtualBox\ VMs/Born2beroots
sha1sum Born2beroots.vdi | awk '{print $1}' > signature.txt

```

> **Note:** Do not boot the VM after generating `signature.txt`, otherwise the `.vdi` file will change and the signature will no longer match.

### 2. Evaluation & Verification Commands

Below are the main commands typically used during the peer-evaluation to inspect the VM configuration:

#### System, OS & Partitions

```bash
# Check Debian version and kernel
uname -a
cat /etc/os-release

# Verify LVM partitioning
lsblk

# Check AppArmor status
sudo aa-status

```

#### Users, Groups & Hostname

```bash
# Check hostname
hostnamectl

# List user groups
groups audgiova
getent group sudo
getent group user42

# Check password expiration policy
sudo chage -l root
sudo chage -l audgiova

```

#### SSH & UFW Firewall

```bash
# Check SSH service status and configuration (port 4242, PermitRootLogin no)
sudo systemctl status ssh
sudo grep -E "Port|PermitRootLogin" /etc/ssh/sshd_config

# Check UFW status and rules
sudo ufw status numbered

# Connect via SSH from host machine
ssh audgiova@localhost -p 4242

```

#### Sudo & Password Policy

```bash
# Check sudo rules
sudo cat /etc/sudoers.d/sudo_config

# Check sudo command logs
sudo ls -la /var/log/sudo/
sudo cat /var/log/sudo/sudo.log

# Check password quality rules (PAM) and login defaults
grep pam_pwquality.so /etc/pam.d/common-password
cat /etc/login.defs | grep -E "PASS_MAX_DAYS|PASS_MIN_DAYS|PASS_WARN_AGE"

```

#### Monitoring Script & Cron

```bash
# Run monitoring script manually
sudo /usr/local/bin/monitoring.sh

# Inspect root crontab (@reboot and every 10 minutes)
sudo crontab -l

# Edit crontab (e.g., to change interval during evaluation)
sudo crontab -e

# Check cron service status
sudo systemctl status cron

```

---

## Project Design Choices & Comparisons

* **Debian vs. Rocky Linux:** Debian was chosen for its stability, lightweight installation without GUI, extensive documentation, and widespread use with `apt` and `AppArmor`.
* **AppArmor vs. SELinux:** AppArmor (default on Debian) uses path-based access control profiles, making it straightforward to configure and audit compared to SELinux's label-based policies (typically used on Rocky Linux/RHEL).
* **UFW vs. firewalld:** UFW (Uncomplicated Firewall) provides a simple and readable interface on top of `iptables`/`nftables` for managing port rules such as allowing only port `4242`.
* **VirtualBox vs. UTM:** Oracle VM VirtualBox was selected for consistent x86_64 virtualization, straightforward snapshot management, and native `.vdi` disk format support.
* **LVM (Logical Volume Manager):** Used with encrypted partitions to allow flexible disk resizing, snapshots, and isolated mount points (`/home`, `/var`, `/srv`, `/tmp`, `/var/log`, etc.).

---

## Resources

* [Debian Official Documentation](https://www.debian.org/doc/)
* [VirtualBox User Manual](https://www.virtualbox.org/manual/)
* [AppArmor Documentation](https://gitlab.com/apparmor/apparmor/-/wikis/Documentation)
* [UFW — Uncomplicated Firewall Guide](https://www.google.com/search?q=https://wiki.debian.org/Uncomplicated%2520Firewall%2520%2528UFW%2529)
* [Debian Cron & Crontab Reference](https://wiki.debian.org/Cron)
* [Linux LVM Architecture (Red Hat / Debian Wiki)](https://wiki.debian.org/LVM)

### AI Usage

AI tools were used during this project for conceptual explanations (LVM, AppArmor, PAM/pwquality, and cron syntax), troubleshooting commands and script formatting, and structuring this documentation. All VM configurations and verification steps were executed and tested manually inside the virtual machine.
