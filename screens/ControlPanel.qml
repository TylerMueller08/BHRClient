import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../widgets"

Rectangle {
    color: "#191a1b"
    radius: 10

    Component {
        id: statusDelegate

        Rectangle {
            id: tile
            readonly property var current: modelData.states[String(Math.round(telemetry.values[modelData.key]))]
            readonly property bool known: telemetry.live && current !== undefined

            Layout.fillWidth: true

            implicitWidth: 170
            implicitHeight: 45
            radius: 10
            color: "#22252A"
            border.width: 2
            border.color: known ? current.color : "#444444"

            Column {
                anchors.centerIn: parent

                Text {
                    anchors.horizontalCenter: parent.horizontalCenter
                    text: modelData.label
                    color: "#999999"
                    font.family: "Segoe UI"
                    font.pixelSize: 12
                }

                Text {
                    anchors.horizontalCenter: parent.horizontalCenter
                    text: tile.known ? tile.current.text : "--"
                    color: tile.known ? tile.current.color : "#777777"
                    font.family: "Segoe UI"
                    font.pixelSize: 16
                    font.weight: Font.Bold
                }
            }
        }
    }

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10
        spacing: 10

        RowLayout {
            HoldButton {
                Layout.fillHeight: true
                Layout.preferredWidth: parent.height
                text: sequence.button
                baseColor: sequence.buttonColor
                needsHold: sequence.buttonHold
                enabled: telemetry.connected && sequence.buttonEnabled
                onActivated: sequence.pressMain()
            }

            Terminal {
                Layout.fillWidth: true
                Layout.fillHeight: true
                Layout.preferredWidth: 2
            }

            HoldButton {
                Layout.fillHeight: true
                Layout.preferredWidth: parent.height
                text: "ABORT"
                holdMs: 500
                baseColor: "#CC0000"
                enabled: telemetry.connected && sequence.canAbort
                onActivated: sequence.pressAbort()
            }
        }

        RowLayout {
            Repeater {
                model: telemetry.statuses
                delegate: statusDelegate
            }
        }
    }
}