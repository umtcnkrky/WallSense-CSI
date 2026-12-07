# Hardware integration status

No hardware is required to run the current project.

A future hardware implementation could investigate supported CSI-capable platforms such as selected Espressif ESP32 variants, subject to the exact chip, SDK, firmware example and CSI API support at implementation time.

Before claiming compatibility, verify the official vendor documentation and example code for:
- CSI capture support on the exact target;
- supported Wi-Fi modes and packet types;
- CSI callback data structure;
- firmware/SDK version compatibility;
- host transport and packet loss behavior.

The existing user's Zyxel router and Realtek RTL8723DE Windows adapter have not been demonstrated to expose raw CSI to this application. Standard Windows RSSI output is not CSI.
