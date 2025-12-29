import subprocess
import datetime
import time
import platform
import re

def ping_host_with_time(host):
    """호스트에 ping을 보내 응답시간을 반환"""
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '1', host]
    try:
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, 
                              stdin=subprocess.DEVNULL, timeout=5, text=True)
        if result.returncode == 0:
            output = result.stdout.lower()
            time_patterns = [
                r'time[<=]?[=\s]*(\d+(?:\.\d+)?)\s*ms',
                r'time[<=]?[=\s]*(\d+(?:\.\d+)?)',
                r'(\d+(?:\.\d+)?)\s*ms',
                r'time[:\s]*(\d+)'
            ]
            for pattern in time_patterns:
                time_match = re.search(pattern, output)
                if time_match:
                    return True, int(float(time_match.group(1)))
            return True, 999
        return False, None
    except:
        return False, None

print("Ctrl+C로 종료하세요")
try:
    while True:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        google_ok, google_ms = ping_host_with_time("google.com")
        local_ok, local_ms = ping_host_with_time("192.168.0.1")
        
        google_str = f"OK({google_ms:4d}ms)" if google_ok and google_ms is not None else "FAIL"
        local_str = f"OK({local_ms:4d}ms)" if local_ok and local_ms is not None else "FAIL"
        
        status = f"{now} ping(google.com):{google_str} ping(192.168.0.1):{local_str}"
        print(status)
        time.sleep(1)
except KeyboardInterrupt:
    print("\n종료되었습니다.")