"""
Módulo de Visualização
=======================
Gráficos, plots 3D e visualizações interativas do sistema.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation
from pathlib import Path

class Visualization:
    """Classe para todas as visualizações do sistema"""
    
    def __init__(self, system):
        """
        Args:
            system: Instância de HydrothermalSystem
        """
        self.system = system
        plt.style.use('seaborn-v0_8-darkgrid')
        
    def plot_reservoir_3d(self, save_path=None):
        """
        Visualização 3D MELHORADA do reservatório com distribuição de pressão
        
        FÍSICA CORRETA:
        - Pressão aumenta LINEARMENTE com a profundidade (p = ρgh)
        - Pressão é UNIFORME em qualquer plano horizontal (Lei de Pascal)
        - As cores nas PAREDES mostram o gradiente vertical de pressão
        """
        fig = plt.figure(figsize=(14, 10))
        ax = fig.add_subplot(111, projection='3d')
        
        # Criar mesh do reservatório
        width, length = 20, 30
        x = np.linspace(0, width, 50)
        y = np.linspace(0, length, 50)
        X, Y = np.meshgrid(x, y)
        
        # Profundidades
        z_surface = self.system.H_reservoir
        z_bottom = 0
        
        # Pressão em função da profundidade
        depths = np.linspace(0, self.system.H_reservoir, 50)
        pressures = [self.system.hydro.pressure(d)['manométrica']/1000 for d in depths]
        
        # ===== SUPERFÍCIE LIVRE (Pressão ~0) =====
        Z_surface = np.ones_like(X) * z_surface
        ax.plot_surface(X, Y, Z_surface, alpha=0.4, color='lightblue', 
                       edgecolor='blue', linewidth=0.5)
        
        # Anotação na superfície
        ax.text(width/2, length/2, z_surface + 3, 
                'SUPERFÍCIE LIVRE\n(p ≈ 0 kPa)', 
                fontsize=11, fontweight='bold', ha='center',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='lightblue', alpha=0.8))
        
        # ===== FUNDO DO RESERVATÓRIO =====
        Z_bottom = np.ones_like(X) * z_bottom
        # Pressão máxima no fundo (uniforme!)
        p_fundo = self.system.hydro.pressure(self.system.H_reservoir)['manométrica']/1000
        
        ax.plot_surface(X, Y, Z_bottom, alpha=0.8, 
                       color=cm.jet(0.95), edgecolor='darkred', linewidth=0.5)
        
        # Anotação no fundo
        ax.text(width/2, length/2, -3, 
                f'FUNDO\n(p = {p_fundo:.1f} kPa)', 
                fontsize=11, fontweight='bold', ha='center',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='red', alpha=0.8))
        
        # ===== PAREDES COM GRADIENTE DE PRESSÃO =====
        z_wall = np.linspace(0, self.system.H_reservoir, 50)
        
        # Parede frontal (y=0)
        X_wall_front, Z_wall_front = np.meshgrid(x, z_wall)
        Y_wall_front = np.zeros_like(X_wall_front)
        P_wall_front = np.array([[self.system.hydro.pressure(self.system.H_reservoir - z)['manométrica']/1000 
                           for _ in x] for z in z_wall])
        ax.plot_surface(X_wall_front, Y_wall_front, Z_wall_front, 
                      facecolors=cm.jet(P_wall_front/np.max(P_wall_front)), 
                      alpha=0.7, edgecolor='gray', linewidth=0.3)
        
        # Parede lateral esquerda (x=0)
        Y_wall_left, Z_wall_left = np.meshgrid(y, z_wall)
        X_wall_left = np.zeros_like(Y_wall_left)
        P_wall_left = np.array([[self.system.hydro.pressure(self.system.H_reservoir - z)['manométrica']/1000 
                           for _ in y] for z in z_wall])
        ax.plot_surface(X_wall_left, Y_wall_left, Z_wall_left, 
                      facecolors=cm.jet(P_wall_left/np.max(P_wall_left)), 
                      alpha=0.7, edgecolor='gray', linewidth=0.3)
        
        # ===== PLANOS HORIZONTAIS (mostram pressão UNIFORME) =====
        # Adicionar 3 planos horizontais em diferentes alturas
        alturas_planos = [z_surface * 0.25, z_surface * 0.5, z_surface * 0.75]
        for h in alturas_planos:
            p_plano = self.system.hydro.pressure(z_surface - h)['manométrica']/1000
            Z_plano = np.ones_like(X) * h
            
            # Plano horizontal transparente
            ax.plot_surface(X, Y, Z_plano, alpha=0.15, 
                          color=cm.jet(p_plano/np.max(pressures)))
            
            # Linha de contorno
            ax.plot(x, np.ones_like(x)*length/2, np.ones_like(x)*h, 
                   'k--', linewidth=1.5, alpha=0.5)
            
            # Anotação
            ax.text(width+2, length/2, h, 
                   f'h={h:.0f}m\np={p_plano:.1f} kPa\n(uniforme!)', 
                   fontsize=8, style='italic',
                   bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.6))
        
        # ===== SETAS INDICANDO GRADIENTE =====
        # Seta vertical mostrando aumento de pressão
        arrow_x, arrow_y = width + 5, length/2
        ax.quiver(arrow_x, arrow_y, z_surface, 0, 0, -z_surface*0.8,
                 color='red', arrow_length_ratio=0.15, linewidth=3, alpha=0.8)
        ax.text(arrow_x, arrow_y, z_surface/2, 
               'p aumenta\ncom profundidade', 
               fontsize=10, fontweight='bold', color='red',
               bbox=dict(boxstyle='round,pad=0.4', facecolor='white', alpha=0.9))
        
        # ===== LABELS E TÍTULO =====
        ax.set_xlabel('Largura (m)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Comprimento (m)', fontsize=12, fontweight='bold')
        ax.set_zlabel('Altura (m)', fontsize=12, fontweight='bold')
        
        title = f'Distribuição de Pressão Hidrostática - Reservatório\n'
        title += f'FÍSICA: p(h) = ρgh | Pressão UNIFORME em planos horizontais'
        ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
        
        # ===== COLORBAR COM EXPLICAÇÃO =====
        m = cm.ScalarMappable(cmap=cm.jet)
        m.set_array(pressures)
        cbar = plt.colorbar(m, ax=ax, pad=0.1, shrink=0.6)
        cbar.set_label('Pressão nas PAREDES (kPa)\nGradiente VERTICAL apenas', 
                      rotation=270, labelpad=25, fontsize=10, fontweight='bold')
        
        # Adicionar texto explicativo
        texto_explicativo = (
            'INTERPRETAÇÃO:\n'
            '• Cores nas PAREDES mostram variação vertical\n'
            '• Planos horizontais têm pressão UNIFORME\n'
            '• Lei de Pascal: p independe de x,y\n'
            f'• Altura: {z_surface:.0f}m | p(fundo): {p_fundo:.1f} kPa'
        )
        fig.text(0.02, 0.02, texto_explicativo, fontsize=9,
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
                verticalalignment='bottom')
        
        # Melhorar visualização
        ax.view_init(elev=20, azim=45)
        ax.grid(True, alpha=0.3)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_moody_diagram(self, save_path=None):
        """Diagrama de Moody com ponto operacional"""
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # Range de Reynolds
        Re_range = np.logspace(3, 8, 500)
        
        # Rugosidades relativas
        eps_d_values = [0.00001, 0.0001, 0.001, 0.005, 0.01, 0.02, 0.05]
        
        # Plotar curvas
        for eps_d in eps_d_values:
            f_values = []
            for Re in Re_range:
                if Re < 2300:
                    f = 64 / Re
                else:
                    f = 0.25 / (np.log10(eps_d/3.7 + 5.74/Re**0.9))**2
                f_values.append(f)
            
            ax.loglog(Re_range, f_values, 'b-', alpha=0.6, linewidth=1.5)
            
            # Label
            idx_label = int(len(Re_range) * 0.85)
            ax.text(Re_range[idx_label], f_values[idx_label], f'ε/D={eps_d:.5f}',
                   fontsize=8, rotation=-10)
        
        # Linha laminar
        Re_lam = np.logspace(2, 3.5, 100)
        f_lam = 64 / Re_lam
        ax.loglog(Re_lam, f_lam, 'r-', linewidth=2.5, label='Laminar: f = 64/Re')
        
        # Região de transição
        ax.axvspan(2300, 4000, alpha=0.2, color='yellow', label='Transição')
        
        # Ponto operacional do sistema
        results = self.system.analyze_pipeline()
        Re_op = results['Reynolds']
        f_op = results['perdas']['f']
        ax.plot(Re_op, f_op, 'ro', markersize=15, label='Ponto Operacional', 
               markeredgecolor='black', markeredgewidth=2, zorder=10)
        ax.annotate(f'Re = {Re_op:.0f}\nf = {f_op:.4f}',
                   xy=(Re_op, f_op), xytext=(Re_op*1.5, f_op*1.5),
                   fontsize=10, fontweight='bold',
                   bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.8),
                   arrowprops=dict(arrowstyle='->', lw=2))
        
        ax.set_xlabel('Número de Reynolds (Re)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Fator de Atrito (f)', fontsize=12, fontweight='bold')
        ax.set_title('Diagrama de Moody - Fator de Atrito', fontsize=14, fontweight='bold')
        ax.grid(True, which='both', alpha=0.3)
        ax.legend(fontsize=10, loc='upper right')
        ax.set_xlim([1e2, 1e8])
        ax.set_ylim([0.008, 0.1])
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_pressure_horizontal_slices(self, save_path=None):
        """
        Visualização dos cortes horizontais mostrando que pressão é UNIFORME
        em cada altura (Lei de Pascal)
        """
        fig, axes = plt.subplots(2, 3, figsize=(16, 10))
        axes = axes.flatten()
        
        # 6 alturas diferentes
        alturas = np.linspace(0, self.system.H_reservoir, 6)
        
        # Grid 2D para cada corte
        x = np.linspace(0, 20, 100)
        y = np.linspace(0, 30, 100)
        X, Y = np.meshgrid(x, y)
        
        for idx, h in enumerate(alturas):
            ax = axes[idx]
            
            # Profundidade correspondente
            profundidade = self.system.H_reservoir - h
            
            # Pressão (UNIFORME em todo o plano!)
            p = self.system.hydro.pressure(profundidade)['manométrica'] / 1000
            
            # Criar campo de pressão uniforme
            P = np.ones_like(X) * p
            
            # Contour plot (todas as linhas são retas porque p é constante!)
            contour = ax.contourf(X, Y, P, levels=50, cmap='jet', vmin=0, 
                                 vmax=self.system.hydro.pressure(self.system.H_reservoir)['manométrica']/1000)
            
            # Adicionar linhas de contorno
            ax.contour(X, Y, P, levels=10, colors='white', alpha=0.3, linewidths=0.5)
            
            # Título
            ax.set_title(f'Corte em h = {h:.1f}m\nProfundidade = {profundidade:.1f}m\n' + 
                        f'p = {p:.2f} kPa (UNIFORME)', 
                        fontsize=11, fontweight='bold')
            
            # Labels
            ax.set_xlabel('Largura (m)', fontsize=9)
            ax.set_ylabel('Comprimento (m)', fontsize=9)
            
            # Colorbar individual
            cbar = plt.colorbar(contour, ax=ax)
            cbar.set_label('Pressão (kPa)', rotation=270, labelpad=15, fontsize=8)
            
            # Adicionar texto explicativo
            ax.text(10, 15, 
                   f'Lei de Pascal:\np é CONSTANTE\nem todo o plano', 
                   fontsize=9, ha='center', va='center',
                   bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7),
                   fontweight='bold')
            
            # Grid
            ax.grid(True, alpha=0.2)
            ax.set_aspect('equal')
        
        # Título geral
        fig.suptitle('Cortes Horizontais do Reservatório\n' + 
                    'FÍSICA: Pressão é UNIFORME em cada plano (∂p/∂x = ∂p/∂y = 0)', 
                    fontsize=16, fontweight='bold', y=0.98)
        
        # Texto explicativo geral
        texto = (
            'INTERPRETAÇÃO FÍSICA:\n'
            '• Cada corte horizontal tem pressão CONSTANTE (mesma cor em todo lugar)\n'
            '• Pressão aumenta APENAS verticalmente: p(z) = ρg(H-z)\n'
            '• Lei de Pascal: pressão em fluido em repouso não varia horizontalmente\n'
            '• Linhas de contorno seriam círculos concêntricos SE houvesse variação horizontal\n'
            f'• Reservatório: {self.system.H_reservoir:.0f}m altura | p(fundo) = {self.system.hydro.pressure(self.system.H_reservoir)["manométrica"]/1000:.1f} kPa'
        )
        fig.text(0.5, 0.01, texto, fontsize=10, ha='center',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.9))
        
        plt.tight_layout(rect=[0, 0.08, 1, 0.96])
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_velocity_profiles(self, save_path=None):
        """Perfis de velocidade laminar e turbulento"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        results = self.system.analyze_pipeline()
        v_mean = results['velocidade']
        R = self.system.D_pipe / 2
        
        # Coordenadas radiais
        r = np.linspace(0, R, 100)
        
        # Perfil laminar
        u_max_lam = 2 * v_mean
        v_lam = u_max_lam * (1 - (r/R)**2)
        
        ax1.plot(v_lam, r, 'b-', linewidth=3, label='Perfil de Velocidade')
        ax1.axhline(y=0, color='k', linewidth=2)
        ax1.axhline(y=R, color='k', linewidth=2)
        ax1.axvline(x=v_mean, color='r', linestyle='--', linewidth=2, label=f'Velocidade Média = {v_mean:.2f} m/s')
        ax1.fill_betweenx(r, 0, v_lam, alpha=0.3)
        ax1.set_xlabel('Velocidade (m/s)', fontsize=11, fontweight='bold')
        ax1.set_ylabel('Raio (m)', fontsize=11, fontweight='bold')
        ax1.set_title('Perfil Laminar (Parabólico)', fontsize=12, fontweight='bold')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Perfil turbulento
        u_max_turb = 1.2 * v_mean
        v_turb = u_max_turb * (1 - r/R)**(1/7)
        
        ax2.plot(v_turb, r, 'b-', linewidth=3, label='Perfil de Velocidade')
        ax2.axhline(y=0, color='k', linewidth=2)
        ax2.axhline(y=R, color='k', linewidth=2)
        ax2.axvline(x=v_mean, color='r', linestyle='--', linewidth=2, label=f'Velocidade Média = {v_mean:.2f} m/s')
        ax2.fill_betweenx(r, 0, v_turb, alpha=0.3)
        ax2.set_xlabel('Velocidade (m/s)', fontsize=11, fontweight='bold')
        ax2.set_ylabel('Raio (m)', fontsize=11, fontweight='bold')
        ax2.set_title('Perfil Turbulento (Lei de Potência 1/7)', fontsize=12, fontweight='bold')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_energy_lines(self, save_path=None):
        """Linha de Energia (LEE) e Linha Piezométrica (LP)"""
        fig, ax = plt.subplots(figsize=(14, 8))
        
        results = self.system.analyze_pipeline()
        
        # Pontos ao longo da tubulação
        n_points = 50
        x = np.linspace(0, self.system.L_pipe, n_points)
        
        # Elevação da tubulação (descida linear do reservatório ao solo)
        z = self.system.H_reservoir - (self.system.H_reservoir / self.system.L_pipe) * x
        
        # Linha de Energia
        h_loss_per_m = results['perdas']['h_total'] / self.system.L_pipe
        LEE = self.system.H_reservoir - h_loss_per_m * x
        
        # Linha Piezométrica
        v = results['velocidade']
        velocity_head = v**2 / (2 * 9.81)
        LP = LEE - velocity_head
        
        # Plotar
        ax.plot(x, LEE, 'r-', linewidth=3, label='Linha de Energia (LEE)', zorder=3)
        ax.plot(x, LP, 'b-', linewidth=3, label='Linha Piezométrica (LP)', zorder=3)
        ax.plot(x, z, 'k-', linewidth=3, label='Elevação da Tubulação', zorder=2)
        ax.fill_between(x, 0, z, alpha=0.3, color='gray', label='Solo')
        
        # Adicionar tubulação
        pipe_thickness = 2
        ax.fill_between(x, z - pipe_thickness/10, z, alpha=0.5, color='darkgray')
        
        # Anotações
        ax.annotate('Reservatório', xy=(0, self.system.H_reservoir), 
                   xytext=(20, self.system.H_reservoir + 5),
                   fontsize=11, fontweight='bold',
                   bbox=dict(boxstyle='round', facecolor='cyan', alpha=0.7),
                   arrowprops=dict(arrowstyle='->', lw=2))
        
        ax.annotate(f'Perda de Carga\nTotal = {results["perdas"]["h_total"]:.2f} m',
                   xy=(self.system.L_pipe/2, LEE[n_points//2]),
                   xytext=(self.system.L_pipe/2 + 30, LEE[n_points//2] + 8),
                   fontsize=10, fontweight='bold',
                   bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.8),
                   arrowprops=dict(arrowstyle='->', lw=2))
        
        # Altura de velocidade
        mid_x = self.system.L_pipe / 2
        mid_idx = n_points // 2
        ax.plot([mid_x, mid_x], [LP[mid_idx], LEE[mid_idx]], 
               'g-', linewidth=2.5, label=f'Altura de Velocidade = {velocity_head:.2f} m')
        ax.annotate('', xy=(mid_x + 5, LEE[mid_idx]), xytext=(mid_x + 5, LP[mid_idx]),
                   arrowprops=dict(arrowstyle='<->', lw=2, color='green'))
        
        ax.set_xlabel('Distância ao longo da tubulação (m)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Elevação (m)', fontsize=12, fontweight='bold')
        ax.set_title('Linha de Energia e Linha Piezométrica', fontsize=14, fontweight='bold')
        ax.legend(fontsize=10, loc='upper right')
        ax.grid(True, alpha=0.3)
        ax.set_xlim([0, self.system.L_pipe])
        ax.set_ylim([0, self.system.H_reservoir + 10])
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def plot_system_schematic(self, save_path=None):
        """Esquema completo do sistema"""
        fig, ax = plt.subplots(figsize=(16, 10))
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 60)
        ax.axis('off')
        
        # Título
        ax.text(50, 57, 'SISTEMA HIDROTÉRMICO INTEGRADO', 
               ha='center', fontsize=18, fontweight='bold',
               bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
        
        results = self.system.complete_analysis()
        
        # Reservatório
        reservoir = patches.Rectangle((5, 35), 20, 15, linewidth=2, 
                                     edgecolor='blue', facecolor='cyan', alpha=0.5)
        ax.add_patch(reservoir)
        ax.text(15, 52, 'RESERVATÓRIO', ha='center', fontsize=11, fontweight='bold')
        ax.text(15, 42, f'H = {self.system.H_reservoir} m', ha='center', fontsize=9)
        ax.text(15, 40, f'P = {results["reservatório"]["pressão_fundo"]["manométrica"]/1000:.1f} kPa', 
               ha='center', fontsize=9)
        
        # Tubulação
        ax.plot([25, 45], [40, 25], 'k-', linewidth=8, label='Tubulação')
        ax.text(35, 33, f'L = {self.system.L_pipe} m', fontsize=9, rotation=-25)
        ax.text(35, 30, f'D = {self.system.D_pipe} m', fontsize=9, rotation=-25)
        ax.text(35, 27, f'Re = {results["tubulação"]["Reynolds"]:.0f}', fontsize=9, rotation=-25)
        
        # Turbina
        turbine = patches.FancyBboxPatch((45, 20), 15, 10, boxstyle="round,pad=0.1",
                                        linewidth=2, edgecolor='red', facecolor='orange', alpha=0.6)
        ax.add_patch(turbine)
        ax.text(52.5, 27, 'TURBINA', ha='center', fontsize=11, fontweight='bold')
        ax.text(52.5, 24, f'P = {results["turbina"]["potência"]["potência_elétrica"]/1000:.1f} kW',
               ha='center', fontsize=9)
        ax.text(52.5, 22, f'η = {results["turbina"]["potência"]["eficiência"]*100:.1f}%',
               ha='center', fontsize=9)
        
        # Gerador
        generator = patches.Circle((70, 25), 5, linewidth=2, 
                                  edgecolor='black', facecolor='yellow', alpha=0.6)
        ax.add_patch(generator)
        ax.text(70, 25, 'G', ha='center', va='center', fontsize=14, fontweight='bold')
        ax.text(70, 19, 'GERADOR', ha='center', fontsize=10, fontweight='bold')
        
        # Conexão turbina-gerador
        ax.plot([60, 65], [25, 25], 'k-', linewidth=4)
        
        # Manômetros
        for i, pos in enumerate([(30, 36), (40, 29), (47, 24)]):
            circle = patches.Circle(pos, 2, linewidth=1.5, 
                                   edgecolor='purple', facecolor='white', alpha=0.8)
            ax.add_patch(circle)
            ax.text(pos[0], pos[1], 'M', ha='center', va='center', 
                   fontsize=10, fontweight='bold', color='purple')
        
        # Balanço de energia
        energy_box = patches.FancyBboxPatch((5, 5), 35, 12, boxstyle="round,pad=0.5",
                                           linewidth=2, edgecolor='green', 
                                           facecolor='lightgreen', alpha=0.4)
        ax.add_patch(energy_box)
        ax.text(22.5, 15, 'BALANÇO DE ENERGIA', ha='center', fontsize=11, fontweight='bold')
        dist = results['balanço_energia']['distribuição']
        ax.text(22.5, 12, f'Energia Útil: {dist["útil_%"]:.1f}%', ha='center', fontsize=9)
        ax.text(22.5, 10, f'Perdas Atrito: {dist["atrito_%"]:.1f}%', ha='center', fontsize=9)
        ax.text(22.5, 8, f'Perdas Térmicas: {dist["térmica_%"]:.1f}%', ha='center', fontsize=9)
        
        # Dados térmicos
        thermal_box = patches.FancyBboxPatch((55, 5), 35, 10, boxstyle="round,pad=0.5",
                                            linewidth=2, edgecolor='red', 
                                            facecolor='lightyellow', alpha=0.4)
        ax.add_patch(thermal_box)
        ax.text(72.5, 13, 'ANÁLISE TÉRMICA', ha='center', fontsize=11, fontweight='bold')
        ax.text(72.5, 11, f'T entrada: {self.system.T_inlet}°C', ha='center', fontsize=9)
        temp_out = results['transferência_calor']['temperatura_saída']
        ax.text(72.5, 9, f'T saída: {temp_out:.2f}°C', ha='center', fontsize=9)
        q_loss = results['transferência_calor']['perda_calor_tubulação']['perda_calor']
        ax.text(72.5, 7, f'Q̇ perdido: {q_loss:.0f} W', ha='center', fontsize=9)
        
        # Setas de fluxo
        ax.annotate('', xy=(45, 25), xytext=(27, 39),
                   arrowprops=dict(arrowstyle='->', lw=3, color='blue'))
        ax.annotate('', xy=(65, 25), xytext=(60, 25),
                   arrowprops=dict(arrowstyle='->', lw=3, color='orange'))
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        return fig
    
    def create_all_plots(self, output_dir=None):
        """Cria todos os plots e salva"""
        if output_dir is None:
            output_dir = Path(__file__).resolve().parent
        else:
            output_dir = Path(output_dir)

        print("Gerando visualizações...")

        self.plot_reservoir_3d(str(output_dir / 'fig1_reservoir_3d.png'))
        print("✓ Reservatório 3D")

        self.plot_moody_diagram(str(output_dir / 'fig2_moody.png'))
        print("✓ Diagrama de Moody")

        self.plot_velocity_profiles(str(output_dir / 'fig3_velocity_profiles.png'))
        print("✓ Perfis de velocidade")

        self.plot_energy_lines(str(output_dir / 'fig4_energy_lines.png'))
        print("✓ Linhas de energia")

        self.plot_system_schematic(str(output_dir / 'fig5_system_schematic.png'))
        print("✓ Esquema do sistema")

        print("\nTodas as visualizações foram geradas!")