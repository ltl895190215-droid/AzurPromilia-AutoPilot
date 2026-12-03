"""无边框窗口控制；不接触引擎，关闭仍触发原生closing保护。"""
class DesktopChrome:
    def __init__(self, window):
        self.window = window
        self.maximized = False
        window.events.maximized += self._maximized
        window.events.restored += self._restored

    def _maximized(self, *_args):
        self.maximized = True

    def _restored(self, *_args):
        self.maximized = False

    def state(self):
        return {'ok': True, 'maximized': bool(self.maximized)}

    def command(self, action):
        if action == 'minimize':self.window.minimize()
        elif action == 'maximize':
            # 无边框窗口上 maximized/restored 事件可能不派发；不能只靠事件记录状态，
            # 否则再次点击仍会执行“最大化”，按钮看着没有变化。按当前状态显式切换并乐观记录。
            target = not self.maximized
            if target:self.window.maximize()
            else:self.window.restore()
            self.maximized = target
        elif action == 'close':self.window.destroy()
        else:raise ValueError('未知窗口操作')
        return {'ok': True, 'maximized': self.maximized}
