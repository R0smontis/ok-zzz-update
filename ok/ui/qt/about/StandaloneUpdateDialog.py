from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from qfluentwidgets import BodyLabel, CheckBox, MessageBoxBase, SubtitleLabel


class StandaloneUpdateDialog(MessageBoxBase):
    def __init__(self, url, parent):
        super().__init__(parent)
        self.url = QUrl(url)
        self.widget.setFixedWidth(432)
        self.viewLayout.addWidget(SubtitleLabel('请更新到 ok-zzz 独立版', self.widget))
        self.message = BodyLabel(
            '旧启动器已停止更新。请将独立版安装到新目录。\n'
            '迁移设置前，请退出新旧两个版本并备份配置。', self.widget)
        self.message.setWordWrap(True)
        self.viewLayout.addWidget(self.message)
        self.skip = CheckBox('不再提醒', self.widget)
        self.viewLayout.addWidget(self.skip)
        self.yesButton.setText('下载与迁移说明')
        self.cancelButton.setText('稍后再说')

    def validate(self):
        if QDesktopServices.openUrl(self.url):
            return True
        self.message.setText('无法打开浏览器，请复制以下网址：\n' + self.url.toString())
        self.message.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.yesButton.setText('重试')
        return False
