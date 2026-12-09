import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../widgets"

Pane {
    topPadding: 0
    bottomPadding: 0
    leftPadding: 20
    rightPadding: 20

    background: Rectangle { color: "#191A1B"; radius: 10 }

    palette.button: "#22252A"
    palette.buttonText: "#CCCCCC"
    palette.window: "#22252A"
    palette.windowText: "#CCCCCC"
    palette.base: "#22252A"
    palette.text: "#CCCCCC"
    palette.highlight: "#2F343A"
    palette.highlightedText: "#FFFFFF"

    palette.disabled.button: "#1C1E21"
    palette.disabled.buttonText: "#5A5F66"
    palette.disabled.window: "#1C1E21"
    palette.disabled.windowText: "#5A5F66"
    palette.disabled.base: "#1C1E21"
    palette.disabled.text: "#5A5F66"
    
    font.family: "Segoe UI"
    font.pointSize: 10
    font.weight: Font.DemiBold

    RowLayout {
        anchors.fill: parent
        spacing: 12

        TMinus {
            Layout.fillHeight: true
        }

        // Flexible Box
        Item {
            Layout.fillWidth: true
        }

        ComboBox {
            Layout.preferredWidth: 150
            enabled: !telemetry.connected
            opacity: enabled ? 1.0 : 0.5
            model: telemetry.ports
            currentIndex: telemetry.ports.indexOf(telemetry.port)
            onActivated: telemetry.port = currentText
            HoverHandler { cursorShape: Qt.PointingHandCursor }
        }

        ComboBox {
            Layout.preferredWidth: 110
            enabled: !telemetry.connected
            opacity: enabled ? 1.0 : 0.5
            model: [9600, 19200, 38400, 57600, 115200, 230400, 460800, 921600]
            currentIndex: model.indexOf(telemetry.baud)
            onActivated: telemetry.baud = model[currentIndex]
            HoverHandler { cursorShape: Qt.PointingHandCursor }
        }

        Button {
            text: "Refresh"
            enabled: !telemetry.connected
            opacity: enabled ? 1.0 : 0.5
            onClicked: telemetry.refreshPorts()
            HoverHandler { cursorShape: Qt.PointingHandCursor }
        }

        Button {
            text: telemetry.connected ? "Disconnect" : "Connect"
            onClicked: telemetry.toggleConnection()
            HoverHandler { cursorShape: Qt.PointingHandCursor }
        }

        Text {
            text: telemetry.status
            color: "#cccccc"
            elide: Text.ElideRight
            font.family: "Segoe UI"
            font.pixelSize: 14
        }

        Rectangle {
            Layout.preferredWidth: 14
            Layout.preferredHeight: 14
            radius: 7
            color: !telemetry.connected ? "#CC0000" : (telemetry.live ? "#2E9E4F" : "#D97706")
        }
    }
}