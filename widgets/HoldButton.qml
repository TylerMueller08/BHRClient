import QtQuick

Rectangle {
    id: root
    
    property string text: ""
    property color baseColor: "#4A4F57"
    property bool needsHold: true
    property int holdMs: 1000
    property real held: 0
    signal activated()

    radius: 10
    color: baseColor
    clip: true
    opacity: enabled ? 1.0 : 0.4

    Rectangle {
        anchors.left: parent.left
        anchors.top: parent.top
        anchors.bottom: parent.bottom
        width: parent.width * root.held
        radius: root.radius
        color: "#FFFFFF"
        opacity: 0.3
    }

    Text {
        anchors.centerIn: parent
        text: root.text
        color: "#FFFFFF"
        font.family: "Segoe UI"
        font.pixelSize: 24
        font.weight: Font.Bold
    }

    Text {
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottom: parent.bottom
        anchors.bottomMargin: 6
        visible: root.needsHold && root.enabled
        text: "Hold for 1 Second"
        color: "#FFFFFF"
        opacity: 0.7
        font.family: "Segoe UI"
        font.pixelSize: 11
    }

    SequentialAnimation {
        id: hold
        NumberAnimation { target: root; property: "held"; from: 0; to: 1; duration: root.holdMs }
        ScriptAction { script: { root.held = 0; root.activated() } }
    }

    MouseArea {
        anchors.fill: parent
        cursorShape: Qt.PointingHandCursor
        onPressed: { if (root.needsHold) hold.restart() }
        onClicked: { if (!root.needsHold) root.activated() }
        onReleased: { hold.stop(); root.held = 0 }
        onCanceled: { hold.stop(); root.held = 0 }
    }
}