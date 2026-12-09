import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "../widgets"

Rectangle {
    color: "#191a1b"
    radius: 10

    RowLayout {
        anchors.fill: parent
        anchors.margins: 10
        spacing: 10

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
            baseColor: "#CC0000"
            enabled: telemetry.connected && sequence.canAbort
            onActivated: sequence.pressAbort()
        }
    }
}