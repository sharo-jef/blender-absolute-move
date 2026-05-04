# Absolute Move

A Blender addon that moves selected objects or mesh vertices to an exact world-space coordinate.

## Features

- **Object Mode**: moves all selected objects so the active object's origin lands at the specified XYZ coordinate.
- **Edit Mode**: moves all selected vertices so their median point lands at the specified XYZ coordinate.
- Accessible from the right-click context menu in the 3D Viewport (both Object and Edit mode).

## Requirements

- Blender 4.0 or later

## Installation

1. Download the latest `absolute_move-vX.Y.Z.zip` from [Releases](../../releases).
2. In Blender, go to **Edit → Preferences → Add-ons → Install…**.
3. Select the downloaded `.zip` file and click **Install Add-on**.
4. Enable the addon by ticking the checkbox next to **Object: Absolute Move**.

## Usage

1. Select one or more objects (Object Mode) or vertices (Edit Mode).
2. Right-click in the 3D Viewport to open the context menu.
3. Click **Move to Absolute Location**.
4. Enter the target world-space XYZ coordinates in the dialog and click **OK**.
