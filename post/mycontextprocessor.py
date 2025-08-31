from django.db import connection
from django.db.models import Count

from .models import *
def getRightINfo(request):
    #分类
    r_cate_post = Post.objects.values('category__cname').annotate(c= Count('*'))

    #近期文章
    r_recent_post = Post.objects.order_by('-created')[:3]

    cursor = connection.cursor()
    #cursor.execute('select created,count(*) as count from t_post GROUP BY strftime("%Y-%m",created) order by count')
    filepost = cursor.execute("""
        SELECT strftime('%Y-%m', created) AS month,
               COUNT(*) AS count
        FROM t_post
        GROUP BY month
        ORDER BY count desc 
    """)
    r_file_post = filepost.fecthall()
    return {'r_cate_post':r_cate_post,'r_recent_post':r_recent_post,'r_file_post':r_file_post}
