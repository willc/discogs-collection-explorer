"""Interactive CLI for Discogs Collection Explorer"""

from rich.console import Console
from rich.panel import Panel
from .client import get_client, get_user
from .collection import get_collection_stats, display_stats, search_collection, find_duplicates
from .wantlist import view_wantlist, search_discogs, add_to_wantlist, remove_from_wantlist

console = Console()

def show_menu():
    """Display main menu"""
    console.print("\n[bold cyan]╔════════════════════════════════════════╗[/bold cyan]")
    console.print("[bold cyan]║  Discogs Collection Explorer          ║[/bold cyan]")
    console.print("[bold cyan]╚════════════════════════════════════════╝[/bold cyan]\n")
    
    console.print("[bold]What do you want to do?[/bold]\n")
    console.print("  [cyan]1[/cyan] - View collection statistics")
    console.print("  [cyan]2[/cyan] - Search collection")
    console.print("  [cyan]3[/cyan] - Find duplicates")
    console.print("  [cyan]4[/cyan] - Manage wantlist")
    console.print("  [cyan]q[/cyan] - Quit\n")

def wantlist_menu(client, user):
    """Wantlist management submenu"""
    while True:
        console.print("\n[bold]Wantlist Options:[/bold]\n")
        console.print("  [cyan]1[/cyan] - View wantlist")
        console.print("  [cyan]2[/cyan] - Add to wantlist")
        console.print("  [cyan]3[/cyan] - Remove from wantlist")
        console.print("  [cyan]b[/cyan] - Back to main menu\n")
        
        choice = input("Enter your choice: ").strip().lower()
        
        if choice == '1':
            view_wantlist(user)
            input("\nPress Enter to continue...")
        
        elif choice == '2':
            query = input("\nSearch Discogs (artist or title): ").strip()
            if query:
                results = search_discogs(client, query)
                if results:
                    choice = input("\nEnter # to add (or Enter to cancel): ").strip()
                    if choice.isdigit():
                        idx = int(choice) - 1
                        if 0 <= idx < len(results):
                            add_to_wantlist(user, results[idx])
            input("\nPress Enter to continue...")
        
        elif choice == '3':
            items = view_wantlist(user)
            if items:
                remove_from_wantlist(user, items)
            input("\nPress Enter to continue...")
        
        elif choice == 'b':
            break
        
        else:
            console.print("\n[red]Invalid choice[/red]")

def main():
    """Main interactive loop"""
    try:
        # Connect to Discogs
        console.print("\n[bold green]Connecting to Discogs...[/bold green]")
        client = get_client()
        user = get_user(client)
        console.print(f"[green]✓ Connected as {user.username}[/green]")
        
        while True:
            show_menu()
            choice = input("Enter your choice: ").strip().lower()
            
            if choice == '1':
                stats = get_collection_stats(user)
                display_stats(stats)
                input("\nPress Enter to continue...")
            
            elif choice == '2':
                console.print("\n[dim]Search matches artist names and album titles[/dim]")
                console.print("[dim]Examples: 'beatles', 'revolver', 'blue note'[/dim]\n")
                query = input("Enter search text (can be multiple words): ").strip()
                if query:
                    search_collection(user, query)
                input("\nPress Enter to continue...")
            
            elif choice == '3':
                find_duplicates(user)
                input("\nPress Enter to continue...")
            
            elif choice == '4':
                wantlist_menu(client, user)
            
            elif choice == 'q':
                console.print("\n[bold green]Thanks for exploring your collection![/bold green]\n")
                break
            
            else:
                console.print("\n[red]Invalid choice. Try again.[/red]")
    
    except Exception as e:
        console.print(f"\n[bold red]Error: {e}[/bold red]\n")
        return 1
    
    return 0

if __name__ == '__main__':
    exit(main())
