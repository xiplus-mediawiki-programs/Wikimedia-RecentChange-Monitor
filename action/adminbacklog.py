import logging
import subprocess
import traceback
from adminbacklog_config import adminbacklog


def main(M, change):
    try:
        wiki = change['wiki']
        if wiki not in ['zhwiki', 'metawiki']:
            return

        M.change_wiki_and_domain(change['wiki'], change['meta']['domain'])

        ctype = change['type']

        if ctype == 'edit':
            if change['title'] == 'Wikipedia:防滥用过滤器/错误报告':
                subprocess.Popen(['php', adminbacklog, '-r', 'affp'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run affp')

            elif change['title'] == 'Wikipedia:存廢覆核請求':
                subprocess.Popen(['php', adminbacklog, '-r', 'drv'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run drv')

            elif change['title'] == 'Wikipedia:更改用户名':
                subprocess.Popen(['php', adminbacklog, '-r', 'uc'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run uc')

            elif change['title'] == 'Wikipedia:当前的破坏':
                subprocess.Popen(['php', adminbacklog, '-r', 'vip'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run vip')

            elif change['title'] == 'Wikipedia:管理员布告板/不当用户名':
                subprocess.Popen(['php', adminbacklog, '-r', 'uaa'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run uaa')

            elif change['title'] == 'Wikipedia:请求保护页面':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfpp'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfpp')

            elif change['title'] == 'Wikipedia:申请解除权限':
                subprocess.Popen(['php', adminbacklog, '-r', 'revoke'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run revoke')

            elif change['title'] == 'Wikipedia:權限申請/申請巡查權':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfrpatrol'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfrpatrol')

            elif change['title'] == 'Wikipedia:權限申請/申請回退權':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfrrollback'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfrrollback')

            elif change['title'] == 'Wikipedia:權限申請/申請IP封禁豁免權':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfripbe'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfripbe')

            elif change['title'] == 'Wikipedia:權限申請/申請巡查豁免權':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfrautoreview'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfrautoreview')

            elif change['title'] == 'Wikipedia:權限申請/申請確認用戶權':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfrconfirm'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfrconfirm')

            elif change['title'] == 'Wikipedia:權限申請/申請大量訊息發送權':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfrmms'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfrmms')

            elif change['title'] == 'Wikipedia:權限申請/申請跨維基導入權':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfrtranswiki'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfrtranswiki')

            elif change['title'] == 'Wikipedia:權限申請/申請模板編輯權':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfrtpe'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfrtpe')

            elif change['title'] == 'Wikipedia talk:AutoWikiBrowser/CheckPage':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfrawb'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfrawb')

            elif change['title'] == 'Wikipedia:机器用户/申请':
                subprocess.Popen(['php', adminbacklog, '-r', 'rfrflood'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rfrflood')

            elif change['title'] == 'Wikipedia:修订版本删除请求':
                subprocess.Popen(['php', adminbacklog, '-r', 'rrd'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run rrd')

            elif change['title'] == 'Wikipedia:頁面存廢討論/疑似侵權':
                subprocess.Popen(['php', adminbacklog, '-r', 'cv'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run cv')

        elif ctype == 'categorize':
            if change['title'] == 'Category:快速删除候选':
                subprocess.Popen(['php', adminbacklog, '-r', 'csd'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run csd')

            elif change['title'] == 'Category:維基百科編輯全保護頁面請求':
                subprocess.Popen(['php', adminbacklog, '-r', 'epfull'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run epfull')

            elif change['title'] == 'Category:維基百科編輯模板保護頁面請求':
                subprocess.Popen(['php', adminbacklog, '-r', 'eptemp'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run eptemp')

            elif change['title'] == 'Category:維基百科編輯延伸確認保護頁面請求':
                subprocess.Popen(['php', adminbacklog, '-r', 'epext'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run epext')

            elif change['title'] == 'Category:維基百科編輯半保護頁面請求':
                subprocess.Popen(['php', adminbacklog, '-r', 'epsemi'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run epsemi')

            elif change['title'] == 'Category:維基百科編輯無保護頁面請求':
                subprocess.Popen(['php', adminbacklog, '-r', 'epnone'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run epnone')

            elif change['title'] == 'Category:封禁及禁制申诉':
                subprocess.Popen(['php', adminbacklog, '-r', 'unblock'],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                logging.debug('run unblock')

        elif ctype == 'log':
            log_type = change['log_type']
            log_action = change['log_action']

            if log_type == 'delete':
                if log_action == 'delete':
                    if wiki == 'zhwiki' and 'WP:CSD' in change['comment']:
                        subprocess.Popen(['php', adminbacklog, '-r', 'csd'],
                                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                        logging.debug('run csd')

    except Exception:
        traceback.print_exc()
        M.error(traceback.format_exc())
