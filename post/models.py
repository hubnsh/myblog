from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField
# Create your models here.
class Category(models.Model):
    cname = models.CharField(max_length=30,unique=True,verbose_name=f'类别名称')

    def __str__(self):
        return self.cname

    class Meta:
        db_table = 't_category'#数据库中所在的表
        verbose_name_plural = f'类别'
class Tag(models.Model):
    tname = models.CharField(max_length=20,unique=True,verbose_name=f'标签名称')

    def  __str__(self):
        return self.tname

    class Meta:
        db_table = 't_tag'
        verbose_name_plural = f'标签'
class Post(models.Model):
    title =models.CharField(max_length=30,unique=True,verbose_name=f'标题')
    desc = models.CharField(max_length=100,verbose_name=f'简介')
    content = RichTextUploadingField(verbose_name=f'内容')
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now=True)
    isdeleted =models.BooleanField(default=False,verbose_name=f'是否删除')
    category = models.ForeignKey(Category,on_delete=models.CASCADE,verbose_name=f'所属类别')
    tag = models.ManyToManyField(Tag,verbose_name=f'所属标签')

    def __str__(self):
        return self.title

    class Meta:
        db_table = 't_post'
        verbose_name_plural = f'帖子'