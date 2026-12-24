#!/bin/sh
# Run after copying the signed MasjidClock.wgt into this tv/ folder.
# Writes its exact size (bytes) and the app version into sssp_config.xml.
cd "$(dirname "$0")" || exit 1
[ -f MasjidClock.wgt ] || { echo "MasjidClock.wgt not found in tv/"; exit 1; }
SIZE=$(wc -c < MasjidClock.wgt | tr -d ' ')
VER=$(sed -n 's/.*<widget[^>]* version="\([0-9.]*\)".*/\1/p' app/config.xml | head -1)
cat > sssp_config.xml <<XML
<widget>
  <ver>$VER</ver>
  <size>$SIZE</size>
  <widgetname>MasjidClock</widgetname>
</widget>
XML
echo "sssp_config.xml: version $VER, size $SIZE bytes"
