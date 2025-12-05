"""
Management command to initialize default categories and sample news sources
"""
from django.core.management.base import BaseCommand
from news.models import Category, NewsSource


class Command(BaseCommand):
    help = 'Initialize default categories and sample news sources'

    def handle(self, *args, **options):
        # Create categories
        categories_data = [
            {'name': 'Military', 'description': 'General military news and updates'},
            {'name': 'Geopolitics', 'description': 'Geopolitical developments and international relations'},
            {'name': 'Navy', 'description': 'Naval forces and maritime defence news'},
            {'name': 'Air Force', 'description': 'Air force and aviation defence news'},
            {'name': 'Army', 'description': 'Army and ground forces news'},
            {'name': 'Cyber', 'description': 'Cybersecurity and cyber defence news'},
            {'name': 'Space', 'description': 'Space defence and satellite news'},
            {'name': 'Technology', 'description': 'Defence technology and innovation'},
            {'name': 'Intelligence', 'description': 'Intelligence and security news'},
            {'name': 'Defence Industry', 'description': 'Defence industry and procurement news'},
        ]

        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name'],
                defaults={'description': cat_data['description']}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created category: {category.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Category already exists: {category.name}'))

        # Create sample news sources (RSS feeds) - DEFENCE FOCUSED ONLY
        sources_data = [
            # ============================================
            # DEFENCE & MILITARY NEWS SOURCES (PRIMARY)
            # ============================================
            {
                'name': 'Defense News',
                'source_type': 'rss',
                'rss_url': 'https://www.defensenews.com/arc/outboundfeeds/rss/',
                'website_url': 'https://www.defensenews.com/',
                'country': 'USA',
                'priority': 10,
                'description': 'Leading defence industry news',
            },
            {
                'name': 'Jane\'s Defence Weekly',
                'source_type': 'rss',
                'rss_url': 'https://www.janes.com/rss',
                'website_url': 'https://www.janes.com/',
                'country': 'UK',
                'priority': 10,
                'description': 'Premium defence intelligence and analysis',
            },
            {
                'name': 'Naval News',
                'source_type': 'rss',
                'rss_url': 'https://www.navalnews.com/feed/',
                'website_url': 'https://www.navalnews.com/',
                'country': 'International',
                'priority': 9,
                'description': 'Naval and maritime defence news',
            },
            {
                'name': 'Air Force Magazine',
                'source_type': 'rss',
                'rss_url': 'https://www.airforcemag.com/feed/',
                'website_url': 'https://www.airforcemag.com/',
                'country': 'USA',
                'priority': 9,
                'description': 'Air Force and aerospace news',
            },
            {
                'name': 'The War Zone',
                'source_type': 'rss',
                'rss_url': 'https://www.thedrive.com/the-war-zone/rss',
                'website_url': 'https://www.thedrive.com/the-war-zone',
                'country': 'USA',
                'priority': 9,
                'description': 'Military and defence technology news',
            },
            {
                'name': 'Defence Blog',
                'source_type': 'rss',
                'rss_url': 'https://defence-blog.com/feed/',
                'website_url': 'https://defence-blog.com/',
                'country': 'International',
                'priority': 8,
                'description': 'International defence news blog',
            },
            {
                'name': 'Breaking Defense',
                'source_type': 'rss',
                'rss_url': 'https://breakingdefense.com/feed/',
                'website_url': 'https://breakingdefense.com/',
                'country': 'USA',
                'priority': 9,
                'description': 'Breaking defence and military news',
            },
            {
                'name': 'Defence Connect',
                'source_type': 'rss',
                'rss_url': 'https://www.defenceconnect.com.au/rss',
                'website_url': 'https://www.defenceconnect.com.au/',
                'country': 'Australia',
                'priority': 7,
                'description': 'Australian defence industry news',
            },
            {
                'name': 'Military Times',
                'source_type': 'rss',
                'rss_url': 'https://www.militarytimes.com/arc/outboundfeeds/rss/',
                'website_url': 'https://www.militarytimes.com/',
                'country': 'USA',
                'priority': 9,
                'description': 'US military news and updates',
            },
            {
                'name': 'Army Times',
                'source_type': 'rss',
                'rss_url': 'https://www.armytimes.com/arc/outboundfeeds/rss/',
                'website_url': 'https://www.armytimes.com/',
                'country': 'USA',
                'priority': 8,
                'description': 'US Army news and updates',
            },
            {
                'name': 'Stars and Stripes',
                'source_type': 'rss',
                'rss_url': 'https://www.stripes.com/rss',
                'website_url': 'https://www.stripes.com/',
                'country': 'USA',
                'priority': 8,
                'description': 'US military news worldwide',
            },
            {
                'name': 'Defense One',
                'source_type': 'rss',
                'rss_url': 'https://www.defenseone.com/rss/',
                'website_url': 'https://www.defenseone.com/',
                'country': 'USA',
                'priority': 9,
                'description': 'Defence policy and technology',
            },
            {
                'name': 'National Defense Magazine',
                'source_type': 'rss',
                'rss_url': 'https://www.nationaldefensemagazine.org/rss',
                'website_url': 'https://www.nationaldefensemagazine.org/',
                'country': 'USA',
                'priority': 8,
                'description': 'NDIA defence industry publication',
            },
            {
                'name': 'Army Recognition',
                'source_type': 'rss',
                'rss_url': 'https://www.armyrecognition.com/rss/',
                'website_url': 'https://www.armyrecognition.com/',
                'country': 'International',
                'priority': 7,
                'description': 'Army equipment and technology news',
            },
            {
                'name': 'Naval Technology',
                'source_type': 'rss',
                'rss_url': 'https://www.naval-technology.com/feed/',
                'website_url': 'https://www.naval-technology.com/',
                'country': 'UK',
                'priority': 8,
                'description': 'Naval technology and equipment',
            },
            {
                'name': 'Airforce Technology',
                'source_type': 'rss',
                'rss_url': 'https://www.airforce-technology.com/feed/',
                'website_url': 'https://www.airforce-technology.com/',
                'country': 'UK',
                'priority': 8,
                'description': 'Air force technology and equipment',
            },
            {
                'name': 'Army Technology',
                'source_type': 'rss',
                'rss_url': 'https://www.army-technology.com/feed/',
                'website_url': 'https://www.army-technology.com/',
                'country': 'UK',
                'priority': 8,
                'description': 'Army technology and equipment',
            },

            # ============================================
            # INDIAN DEFENCE NEWS
            # ============================================
            {
                'name': 'Economic Times - Defence',
                'source_type': 'rss',
                'rss_url': 'https://economictimes.indiatimes.com/news/defence/rssfeeds/4800347.cms',
                'website_url': 'https://economictimes.indiatimes.com/news/defence',
                'country': 'India',
                'priority': 9,
                'description': 'Indian defence news from Economic Times',
            },

            # ============================================
            # MIDDLE EAST & CONFLICT ZONES
            # ============================================
            {
                'name': 'Jerusalem Post - Defence',
                'source_type': 'rss',
                'rss_url': 'https://www.jpost.com/rss/rssfeedsdefense',
                'website_url': 'https://www.jpost.com/',
                'country': 'Israel',
                'priority': 8,
                'description': 'Israeli and Middle East defence news',
            },

            # ============================================
            # US NATIONAL SECURITY
            # ============================================
            {
                'name': 'Washington Post - National Security',
                'source_type': 'rss',
                'rss_url': 'https://feeds.washingtonpost.com/rss/national/national-security',
                'website_url': 'https://www.washingtonpost.com/national-security/',
                'country': 'USA',
                'priority': 9,
                'description': 'National security news from Washington Post',
            },

            # ============================================
            # UK DEFENCE
            # ============================================
            {
                'name': 'The Guardian - Defence',
                'source_type': 'rss',
                'rss_url': 'https://www.theguardian.com/uk/defence/rss',
                'website_url': 'https://www.theguardian.com/uk/defence',
                'country': 'UK',
                'priority': 8,
                'description': 'UK defence news from The Guardian',
            },

            # ============================================
            # ASIA-PACIFIC SECURITY
            # ============================================
            {
                'name': 'The Diplomat',
                'source_type': 'rss',
                'rss_url': 'https://thediplomat.com/feed/',
                'website_url': 'https://thediplomat.com/',
                'country': 'Japan',
                'priority': 8,
                'description': 'Asia-Pacific security analysis and news',
            },

            # ============================================
            # UKRAINE/RUSSIA CONFLICT
            # ============================================
            {
                'name': 'Kyiv Independent',
                'source_type': 'rss',
                'rss_url': 'https://kyivindependent.com/feed/',
                'website_url': 'https://kyivindependent.com/',
                'country': 'Ukraine',
                'priority': 8,
                'description': 'Ukrainian news and war coverage',
            },
            {
                'name': 'Ukrinform',
                'source_type': 'rss',
                'rss_url': 'https://www.ukrinform.net/rss/block-lastnews',
                'website_url': 'https://www.ukrinform.net/',
                'country': 'Ukraine',
                'priority': 8,
                'description': 'Ukrainian national news agency',
            },

            # ============================================
            # DEFENCE THINK TANKS & ANALYSIS
            # ============================================
            {
                'name': 'CSIS - Center for Strategic Studies',
                'source_type': 'rss',
                'rss_url': 'https://www.csis.org/analysis/feed',
                'website_url': 'https://www.csis.org/',
                'country': 'USA',
                'priority': 8,
                'description': 'Strategic and defence policy analysis',
            },
            {
                'name': 'RAND Corporation',
                'source_type': 'rss',
                'rss_url': 'https://www.rand.org/content/rand/blog.rss.xml',
                'website_url': 'https://www.rand.org/',
                'country': 'USA',
                'priority': 8,
                'description': 'Defence and security research',
            },
            {
                'name': 'War on the Rocks',
                'source_type': 'rss',
                'rss_url': 'https://warontherocks.com/feed/',
                'website_url': 'https://warontherocks.com/',
                'country': 'USA',
                'priority': 9,
                'description': 'National security commentary and analysis',
            },
            {
                'name': 'Foreign Affairs',
                'source_type': 'rss',
                'rss_url': 'https://www.foreignaffairs.com/rss.xml',
                'website_url': 'https://www.foreignaffairs.com/',
                'country': 'USA',
                'priority': 8,
                'description': 'Foreign policy and international security',
            },
            {
                'name': 'RUSI - Royal United Services Institute',
                'source_type': 'rss',
                'rss_url': 'https://rusi.org/rss.xml',
                'website_url': 'https://rusi.org/',
                'country': 'UK',
                'priority': 9,
                'description': 'Defence and security think tank',
            },
            {
                'name': 'IISS - International Institute for Strategic Studies',
                'source_type': 'rss',
                'rss_url': 'https://www.iiss.org/blogs/rss',
                'website_url': 'https://www.iiss.org/',
                'country': 'UK',
                'priority': 9,
                'description': 'Strategic and defence analysis',
            },
        ]

        for source_data in sources_data:
            source, created = NewsSource.objects.get_or_create(
                name=source_data['name'],
                defaults=source_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created source: {source.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Source already exists: {source.name}'))

        self.stdout.write(self.style.SUCCESS('\nInitialization complete!'))

