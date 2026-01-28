"""Wantlist browsing and management"""

from rich.console import Console
from rich.table import Table

console = Console()

def view_wantlist(user):
    """Display user's wantlist"""
    console.print("\n[bold cyan]Fetching your wantlist...[/bold cyan]\n")
    
    wantlist = user.wantlist
    
    if not wantlist or len(wantlist) == 0:
        console.print("[yellow]Your wantlist is empty![/yellow]")
        return
    
    table = Table(show_header=True)
    table.add_column("#", style="dim", justify="right")
    table.add_column("Artist", style="cyan")
    table.add_column("Title", style="white")
    table.add_column("Year", justify="right", style="yellow")
    table.add_column("Rating", justify="center", style="green")
    table.add_column("Notes", style="dim")
    
    items = []
    for idx, item in enumerate(wantlist, 1):
        release = item.release
        items.append(item)
        
        # Get rating (0-5 scale, or empty)
        rating = "★" * item.rating if item.rating else "-"
        
        # Get notes if any
        notes = item.notes[:50] if item.notes else ""
        if item.notes and len(item.notes) > 50:
            notes += "..."
        
        table.add_row(
            str(idx),
            ', '.join([a.name for a in release.artists]),
            release.title,
            str(release.year) if release.year else "N/A",
            rating,
            notes
        )
    
    console.print(table)
    console.print(f"\n[green]Total items on wantlist: {len(items)}[/green]")
    
    return items

def search_discogs(client, query):
    """Search the Discogs database for releases"""
    console.print(f"\n[bold cyan]Searching Discogs for: {query}[/bold cyan]\n")
    
    try:
        results = client.search(query, type='release')
        
        # Show first 20 results
        releases = []
        table = Table(show_header=True)
        table.add_column("#", style="dim", justify="right")
        table.add_column("Artist", style="cyan")
        table.add_column("Title", style="white")
        table.add_column("Year", justify="right", style="yellow")
        table.add_column("Label", style="magenta")
        table.add_column("Format", style="green")
        
        count = 0
        for result in results:
            if count >= 20:
                break
            
            releases.append(result)
            
            # Safely get artist name
            artist_name = "Unknown"
            if hasattr(result, 'artists') and result.artists:
                artist_name = result.artists[0].name
            
            # Safely get year
            year = "N/A"
            if hasattr(result, 'year') and result.year:
                year = str(result.year)
            
            # Safely get label - convert to string
            label = "N/A"
            if hasattr(result, 'labels') and result.labels:
                label = str(result.labels[0]) if result.labels[0] else "N/A"
            
            # Safely get format - convert to string
            format_name = "N/A"
            if hasattr(result, 'formats') and result.formats:
                format_name = str(result.formats[0]) if result.formats[0] else "N/A"
            
            table.add_row(
                str(count + 1),
                artist_name,
                result.title,
                year,
                label,
                format_name
            )
            
            count += 1
        
        console.print(table)
        console.print(f"\n[dim]Showing {len(releases)} results[/dim]")
        
        return releases
    
    except Exception as e:
        console.print(f"[red]Search failed: {e}[/red]")
        import traceback
        traceback.print_exc()
        return []

def add_to_wantlist(user, release):
    """Add a release to the wantlist"""
    try:
        # Get optional notes and rating
        console.print("\n[dim]Optional: Add notes (press Enter to skip)[/dim]")
        notes = input("Notes: ").strip()
        
        console.print("\n[dim]Optional: Add rating 1-5 (press Enter to skip)[/dim]")
        rating_input = input("Rating: ").strip()
        rating = int(rating_input) if rating_input and rating_input.isdigit() else 0
        
        # Add to wantlist
        user.wantlist.add(release, notes=notes if notes else None, rating=rating if rating > 0 else None)
        console.print(f"\n[green]✓ Added to wantlist![/green]")
        
    except Exception as e:
        console.print(f"\n[red]Failed to add to wantlist: {e}[/red]")

def remove_from_wantlist(user, wantlist_items):
    """Remove an item from wantlist"""
    try:
        choice = input("\nEnter # to remove (or 'c' to cancel): ").strip()
        
        if choice.lower() == 'c':
            return
        
        if not choice.isdigit():
            console.print("[red]Invalid choice[/red]")
            return
        
        idx = int(choice) - 1
        if idx < 0 or idx >= len(wantlist_items):
            console.print("[red]Invalid number[/red]")
            return
        
        item = wantlist_items[idx]
        release = item.release
        
        # Confirm
        confirm = input(f"\nRemove '{release.artists[0].name} - {release.title}'? (y/n): ").strip().lower()
        if confirm == 'y':
            user.wantlist.remove(release)
            console.print(f"\n[green]✓ Removed from wantlist[/green]")
        else:
            console.print("\n[yellow]Cancelled[/yellow]")
    
    except Exception as e:
        console.print(f"\n[red]Failed to remove: {e}[/red]")
