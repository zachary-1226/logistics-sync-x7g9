#!/usr/bin/env python
import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "portal_core.settings")

    from django.core.management import execute_from_command_line

    if len(sys.argv) > 1 and sys.argv[1] == "runserver" and os.environ.get('RUN_MAIN') != 'true':
        print("\n" + "="*50)
        print("Zachary 的本地物流管理服务已启动，一切正常...")
        print("="*50 + "\n")

    execute_from_command_line(sys.argv)
