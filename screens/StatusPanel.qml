import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

Pane {
    padding: 10
    background: Rectangle { color: "#191A1B"; radius: 10 }

    palette.button: "#22252A"
    palette.buttonText: "#CCCCCC"
    palette.window: "#22252A"
    palette.windowText: "#CCCCCC"
    palette.base: "#22252A"
    palette.text: "#CCCCCC"
    palette.highlight: "#2F343A"
    palette.highlightedText: "#FFFFFF"

    RowLayout {
        anchors.fill: parent
        spacing: 10

        Rectangle {
            width: 14; height: 14; radius: 7
            color: !telemetry.connected ? "#CC0000" : (telemetry.live ? "#2E9E4F" : "#D97706")
        }

        ComboBox {
            Layout.preferredWidth: 150
            enabled: !telemetry.connected
            model: telemetry.ports
            currentIndex: telemetry.ports.indexOf(telemetry.port)
            onActivated: telemetry.port = currentText
            HoverHandler { cursorShape: Qt.PointingHandCursor }
        }

        ComboBox {
            Layout.preferredWidth: 110
            enabled: !telemetry.connected
            model: [9600, 19200, 38400, 57600, 115200, 230400, 460800, 921600]
            currentIndex: model.indexOf(telemetry.baud)
            onActivated: telemetry.baud = model[currentIndex]
            HoverHandler { cursorShape: Qt.PointingHandCursor }
        }

        Button {
            text: "Refresh"
            enabled: !telemetry.connected
            onClicked: telemetry.refreshPorts()
            HoverHandler { cursorShape: Qt.PointingHandCursor }
        }

        Button {
            text: telemetry.connected ? "Disconnect" : "Connect"
            onClicked: telemetry.toggleConnection()
            HoverHandler { cursorShape: Qt.PointingHandCursor }
        }

        Text {
            Layout.fillWidth: true
            text: telemetry.status + (telemetry.connected ? "   |   " + telemetry.rate + " Hz" : "")
            color: "#cccccc"
            elide: Text.ElideRight
            font.family: "Segoe UI"
            font.pixelSize: 14
        }
    }
}