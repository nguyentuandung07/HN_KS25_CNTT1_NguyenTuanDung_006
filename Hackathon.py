from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()

class Validater:
    @staticmethod
    def get_string(prompt, required=True):
        while True:
            value = console.input(f"[bold yellow]{prompt}[/bold yellow]: ").strip()
            if required and not value:
                console.print("[bold red]Lỗi:[/bold red] Không được để trống. Vui lòng nhập lại!")
            else:
                return value
            
    @staticmethod
    def get_int(prompt, min_val=None, max_val=None):
        while True:
            try:
                value = int(console.input(f"[bold yellow]{prompt}[/bold yellow]: ").strip())
                if min_val is not None and value < min_val:
                    console.print(f"[bold red]Lỗi:[/bold red] Giá trị phải >= {min_val}")
                elif max_val is not None and value > max_val:
                    console.print(f"[bold red]Lỗi:[/bold red] Giá trị phải <= {max_val}")
                else:
                    return value
            except ValueError:
                console.print("[bold red]Lỗi:[/bold red] Vui lòng nhập số nguyên hợp lệ!")

class MovieTicket:
    def __init__(self, id: str, customer_name: str, movie_name: str, ticket_price: int, quantity: int, discount: int):
        self.id = id
        self.customer_name = customer_name
        self.movie_name = movie_name
        self.ticket_price = ticket_price
        self.quantity = quantity
        self.discount = discount 

        self.total_revenue = 0
        self.revenue_type = ""

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = (self.ticket_price * self.quantity) - self.discount
        self.total_revenue = revenue if revenue >= 0 else 0

    def classify_revenue(self):
        if self.total_revenue < 200000: 
            self.revenue_type = "Thấp"
        elif self.total_revenue < 500000: 
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 1000000: 
            self.revenue_type = "Cao"
        else: 
            self.revenue_type = "Rất cao"

class MovieTicketManager:
    def __init__(self):
        self.tickets = []

    def _find_ticket(self, ticket_id: str):
        for t in self.tickets:
            if t.id.lower() == ticket_id.lower():
                return t
        return None

    def _render_table_ticket(self, tickets_list: list = None, s_title: str = "DANH SÁCH VÉ XEM PHIM"):
        if tickets_list is None:
            tickets_list = self.tickets

        if not tickets_list:
            console.print("\n[bold yellow]Danh sách vé xem phim đang rỗng![/bold yellow]\n")
            return

        table = Table(title=s_title, show_header=True, header_style="bold magenta")
        table.add_column("Mã Vé", style="dim", width=8)
        table.add_column("Tên Khách Hàng", min_width=20)
        table.add_column("Tên Phim", min_width=20)
        table.add_column("Giá Một Vé", justify="right")
        table.add_column("Số Lượng", justify="center")
        table.add_column("Giảm Giá", justify="right")
        table.add_column("Tổng Doanh Thu", justify="right", style="green")
        table.add_column("Phân Loại", justify="center")

        for t in tickets_list:
            table.add_row(
                t.id,
                t.customer_name,
                t.movie_name,
                f"{t.ticket_price:,}",
                str(t.quantity),
                f"{t.discount:,}",
                f"{t.total_revenue:,}",
                t.revenue_type
            )
        console.print(table)
    
    def add_ticket(self):
        console.print(Panel("[bold green]THÊM VÉ XEM PHIM MỚI[/bold green]"))
        
        while True:
            new_id = Validater.get_string("Nhập Mã Vé")
            if self._find_ticket(new_id):
                console.print("[bold red]Lỗi:[/bold red] Mã vé đã tồn tại. Vui lòng nhập mã khác!")
            else:
                break

        new_customer_name = Validater.get_string("Nhập Tên Khách Hàng")
        new_movie_name = Validater.get_string("Nhập Tên Phim")
        new_ticket_price = Validater.get_int("Nhập Giá Một Vé", min_val=0)
        new_quantity = Validater.get_int("Nhập Số Lượng Vé (1-100)", min_val=1, max_val=100)
        new_discount = Validater.get_int("Nhập Giảm Giá", min_val=0)

        new_ticket = MovieTicket(
            new_id, new_customer_name, new_movie_name, 
            new_ticket_price, new_quantity, new_discount
        )
        self.tickets.append(new_ticket)
        console.print("\n[bold green]Thêm vé xem phim thành công![/bold green]\n")

    def show_all(self):
        self._render_table_ticket(self.tickets)

    def update_ticket(self):
        console.print(Panel("[bold cyan]CẬP NHẬT VÉ XEM PHIM[/bold cyan]"))
        ticket_id = Validater.get_string("Nhập Mã Vé Cần Cập Nhật")
        ticket = self._find_ticket(ticket_id)

        if not ticket:
            console.print("\n[bold red]Không tìm thấy vé xem phim cần cập nhật![/bold red]\n")
            return

        console.print(f"[dim]Đang cập nhật cho vé: {ticket.id} - Khách: {ticket.customer_name}[/dim]")
        
        ticket.ticket_price = Validater.get_int("Nhập Giá Một Vé Mới", min_val=0)
        ticket.quantity = Validater.get_int("Nhập Số Lượng Vé Mới (1-100)", min_val=1, max_val=100)
        ticket.discount = Validater.get_int("Nhập Giảm Giá Mới", min_val=0)

        ticket.calculate_revenue()
        ticket.classify_revenue()

        console.print("\n[bold green]Cập nhật vé xem phim thành công![/bold green]\n")

    def delete_ticket(self):
        console.print(Panel("[bold red]XÓA VÉ XEM PHIM[/bold red]"))
        ticket_id = Validater.get_string("Nhập Mã Vé Cần Xóa")
        ticket = self._find_ticket(ticket_id)

        if not ticket:
            console.print("\n[bold red]Không tìm thấy vé xem phim cần xóa![/bold red]\n")
            return

        while True:
            confirm = console.input("[bold yellow]Bạn có chắc muốn xóa vé xem phim này không? (Y/N)[/bold yellow]: ").strip().lower()
            if confirm == 'y':
                self.tickets.remove(ticket)
                console.print("\n[bold green]Xóa vé xem phim thành công![/bold green]\n")
                break
            elif confirm == 'n':
                console.print("\n[bold yellow]Đã hủy thao tác xóa![/bold yellow]\n")
                break
            else:
                console.print("[bold red]Lựa chọn không hợp lệ. Vui lòng nhập Y hoặc N![/bold red]")

    def search_ticket(self):
        console.print(Panel("[bold blue]TÌM KIẾM VÉ XEM PHIM[/bold blue]"))
        keyword = Validater.get_string("Nhập từ khóa tìm kiếm (Tên khách / Tên phim)").lower()
        
        results = [
            t for t in self.tickets 
            if keyword in t.customer_name.lower() or keyword in t.movie_name.lower()
        ]

        if not results:
            console.print("\n[bold red]Không tìm thấy vé xem phim phù hợp![/bold red]\n")
        else:
            self._render_table_ticket(results, s_title=f"KẾT QUẢ TÌM KIẾM: '{keyword}'")

    def run(self):
        menu_text = (
            "[bold cyan]1. Hiển thị danh sách vé xem phim[/bold cyan]\n"
            "[bold cyan]2. Thêm vé xem phim mới[/bold cyan]\n"
            "[bold cyan]3. Cập nhật vé xem phim[/bold cyan]\n"
            "[bold cyan]4. Xóa vé xem phim[/bold cyan]\n"
            "[bold cyan]5. Tìm kiếm vé xem phim[/bold cyan]\n"
            "[bold red]6. Thoát[/bold red]"
        )

        while True:
            console.print(Panel(menu_text, title="HỆ THỐNG QUẢN LÝ VÉ XEM PHIM  ", border_style="cyan"))
            choice = console.input("> [bold yellow]Nhập lựa chọn của bạn:[/bold yellow] ").strip()
            
            match choice:
                case "1":
                    self.show_all()
                case "2":
                    self.add_ticket()
                case "3":
                    self.update_ticket()
                case "4":
                    self.delete_ticket()
                case "5":
                    self.search_ticket()
                case "6":
                    console.print("[bold green]Cảm ơn bạn đã sử dụng hệ thống quản lý vé xem phim![/bold green]\n")
                    break
                case _:
                    console.print("[bold red]Lựa chọn không hợp lệ! Vui lòng chọn (1-6)[/bold red]\n")

if __name__ == "__main__":
    main = MovieTicketManager()
    main.run()