# These and other macros are documented in dhd/droid-hal-device.inc
# Feel free to cleanup this file by removing comments, once you have memorised them ;)

%define device luigi
%define vendor realme

%define lunch_device lineage_luigi-ap2a-userdebug
%define _smp_mflags -j6
%define hadk_make_target XMLLINT=/usr/bin/xmllint hybris-hal

%define vendor_pretty Realme
%define device_pretty Realme 10 Pro 5G

%define droid_target_aarch64 1
#define installable_zip 1 (A/B fastboot device; no hybris-updater-script)

%define straggler_files \
/bugreports\
/cache\
/d\
/sdcard\
%{nil}

%include rpm/dhd/droid-hal-device.inc

# IMPORTANT if you want to comment out any macros in your .spec, delete the %
# sign, otherwise they will remain defined! E.g.:
#define some_macro "I'll not be defined because I don't have % in front"

