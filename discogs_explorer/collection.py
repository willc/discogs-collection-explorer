"""Collection browsing and analysis"""

from collections import Counter
from rich.console import Console
from rich.table import Table
from tabulate import tabulate

console = Console()

def get_collection_stats(user):
    """Get overall collection statistics"""
    console.print("\n[bold cyan]Fetching your collection...[/bold cyan]")
    console.print("(this might take a minute for large collections)\n")
    
    collection = user.collection_folders[0].releases
    
    # Gather stats
    total = 0
    artists = Counter()
    labels = Counter()
    years = Counter()
    genres = Counter()
    formats = Counter()
    
    for item in collection:
        total += 1
        release = item.release
        
        # Artists
        for artist in release.artists:
            artists[artist.name] += 1
        
        # Labels
        for label in release.labels:
            labels[label.name] += 1
        
        # Year
        if release.year:
            decade = (release.year // 10) * 10
            years[f"{decade}s"] += 1
        
        # Genres
        for genre in release.genres:
            genres[genre] += 1
        
        # Formats
        for format_info in release.formats:
            formats[format_info['name']] += 1
        
        # Progress indicator
        if total % 50 == 0:
            console.print(f"Processed {total} releases...")
    
    return {
        'total': total,
        'artists': artists,
        'labels': labels,
        'years': years,
        'genres': genres,
        'formats': formats
    }

def display_stats(stats):
    """Display collection statistics in a nice format"""
    console.print(f"\n[bold green]Collection Overview[/bold green]")
    console.print(f"Total releases: {stats['total']}\n")
    
    # Top artists
    console.print("[bold]Top 10 Artists:[/bold]")
    table = Table(show_header=True)
    table.add_column("Artist", style="cyan")
    table.add_column("Releases", justify="right", style="green")
    
    for artist, count in stats['artists'].most_common(10):
        table.add_row(artist, str(count))
    console.print(table)
    console.print()
    
    # Top labels
    console.print("[bold]Top 10 Labels:[/bold]")
    table = Table(show_header=True)
    table.add_column("Label", style="cyan")
    table.add_column("Releases", justify="right", style="green")
    
    for label, count in stats['labels'].most_common(10):
        table.add_row(label, str(count))
    console.print(table)
    console.print()
    
    # Formats
    console.print("[bold]Formats:[/bold]")
    table = Table(show_header=True)
    table.add_column("Format", style="cyan")
    table.add_column("Count", justify="right", style="green")
    
    for format_name, count in stats['formats'].most_common():
        table.add_row(format_name, str(count))
    console.print(table)
    console.print()
    
    # Decades
    console.print("[bold]By Decade:[/bold]")
    table = Table(show_header=True)
    table.add_column("Decade", style="cyan")
    table.add_column("Releases", justify="right", style="green")
    
    for decade, count in sorted(stats['years'].items()):
        table.add_row(decade, str(count))
    console.print(table)
    console.print()
    
    # Genres
    console.print("[bold]Top Genres:[/bold]")
    table = Table(show_header=True)
    table.add_column("Genre", style="cyan")
    table.add_column("Releases", justify="right", style="green")
    
    for genre, count in stats['genres'].most_common(10):
        table.add_row(genre, str(count))
    console.print(table)

def search_collection(user, query):
    """Search collection by artist or title"""
    console.print(f"\n[bold cyan]Searching for: {query}[/bold cyan]\n")
    
    collection = user.collection_folders[0].releases
    results = []
    
    for item in collection:
        release = item.release
        
        # Search in artist names and title
        artist_names = ' '.join([a.name for a in release.artists]).lower()
        title = release.title.lower()
        query_lower = query.lower()
        
        if query_lower in artist_names or query_lower in title:
            results.append({
                'artist': ', '.join([a.name for a in release.artists]),
                'title': release.title,
                'year': release.year or 'N/A',
                'label': release.labels[0].name if release.labels else 'N/A',
                'format': release.formats[0]['name'] if release.formats else 'N/A'
            })
    
    if results:
        table = Table(show_header=True)
        table.add_column("Artist", style="cyan")
        table.add_column("Title", style="white")
        table.add_column("Year", justify="right", style="yellow")
        table.add_column("Label", style="magenta")
        table.add_column("Format", style="green")
        
        for r in results:
            table.add_row(
                r['artist'],
                r['title'],
                str(r['year']),
                r['label'],
                r['format']
            )
        console.print(table)
        console.print(f"\n[green]Found {len(results)} releases[/green]")
    else:
        console.print("[yellow]No results found[/yellow]")

def find_duplicates(user):
    """Find duplicate artists or releases"""
    console.print("\n[bold cyan]Looking for duplicates...[/bold cyan]\n")
    
    collection = user.collection_folders[0].releases
    titles = Counter()
    
    for item in collection:
        release = item.release
        # Use artist + title as key
        key = f"{release.artists[0].name} - {release.title}"
        titles[key] += 1
    
    duplicates = {k: v for k, v in titles.items() if v > 1}
    
    if duplicates:
        table = Table(show_header=True)
        table.add_column("Release", style="cyan")
        table.add_column("Count", justify="right", style="red")
        
        for release, count in sorted(duplicates.items(), key=lambda x: x[1], reverse=True):
            table.add_row(release, str(count))
        
        console.print(table)
        console.print(f"\n[yellow]Found {len(duplicates)} duplicates (probably different pressings)[/yellow]")
    else:
        console.print("[green]No duplicates found![/green]")
