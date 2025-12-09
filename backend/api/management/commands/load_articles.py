import json
import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from api.models import Article
from datetime import datetime


class Command(BaseCommand):
    help = 'Load articles from JSON file'

    def add_arguments(self, parser):
        parser.add_argument(
            '--json-file',
            type=str,
            default='data.json',
            help='Path to JSON file with articles'
        )

    def handle(self, *args, **options):
        json_file = options['json_file']
        
        # Get the project root directory (two levels up from this file)
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
        json_path = os.path.join(project_root, json_file)
        
        if not os.path.exists(json_path):
            self.stdout.write(self.style.ERROR(f'File {json_path} not found'))
            return
        
        # Get or create a default user
        user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@example.com',
                'is_staff': True,
                'is_superuser': True
            }
        )
        if created:
            user.set_password('admin')
            user.save()
            self.stdout.write(self.style.SUCCESS(f'Created user: {user.username}'))
        
        # Load JSON data
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        articles = data.get('articles', [])
        
        # Clear existing articles (optional - comment out if you want to keep existing)
        # Article.objects.all().delete()
        
        created_count = 0
        updated_count = 0
        
        for article_data in articles:
            # Parse date
            date_str = article_data.get('date', '')
            try:
                created_at = datetime.strptime(date_str, '%Y-%m-%d')
            except:
                created_at = datetime.now()
            
            # Convert tags list to comma-separated string
            tags = article_data.get('tags', [])
            tags_str = ', '.join(tags) if isinstance(tags, list) else str(tags)
            
            # Create or update article
            article, created = Article.objects.update_or_create(
                title=article_data['title'],
                defaults={
                    'author': user,
                    'desc': article_data.get('desc', ''),
                    'content': article_data.get('content', ''),
                    'tags': tags_str,
                    'created_at': created_at,
                }
            )
            
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f'Created: {article.title}'))
            else:
                updated_count += 1
                self.stdout.write(self.style.WARNING(f'Updated: {article.title}'))
        
        self.stdout.write(self.style.SUCCESS(
            f'\nSuccessfully processed {len(articles)} articles: '
            f'{created_count} created, {updated_count} updated'
        ))

