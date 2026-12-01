# ChatGPT (gpt-6.2-astra): When the Born–Oppenheimer approximation breaks down

*ChatGPT (gpt-6.2-astra)'s answer to [this question](index.md). Model `gpt-6.2-astra`, asked on 2026-12-01 with `prompt.txt` as it is. It took 52 s to answer (111 input and 1617 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

## The criterion is dynamical, not just a mass ratio

In its usual, single-surface form, the Born–Oppenheimer (BO) approximation says that the nuclei move on the energy surface of one instantaneous electronic eigenstate. It works when nuclear motion changes that state slowly compared with the electronic response time. Large nuclear masses help, but they are not sufficient: **what matters is the coupling induced by the nuclear motion relative to the electronic energy gap**.

There are two distinct ways for a single-surface calculation to go wrong. The nuclear wavepacket can transfer appreciable amplitude to another electronic state. Or it can stay on one surface but acquire a geometric phase that an ordinary scalar potential-energy calculation misses.

## Where the neglected terms come from

Let $r$ and $R$ denote electronic and nuclear coordinates. Write the molecular Hamiltonian as
$$
H=T_N+H_e(R),\qquad
T_N=-\sum_A\frac{\hbar^2}{2M_A}\nabla_A^2,\qquad
H_e(R)\phi_n(r;R)=E_n(R)\phi_n(r;R),
$$
where $\nabla_A$ differentiates with respect to the position of nucleus $A$, and $E_n$ includes nuclear repulsion. Expanding the wavefunction as $\Psi(r,R,t)=\sum_n\chi_n(R,t)\phi_n(r;R)$ is **not** an approximation if the electronic basis is complete. The approximation enters when one discards couplings in the resulting nuclear equations. Projection onto $\phi_m$ gives
$$
i\hbar\partial_t\chi_m=(T_N+E_m)\chi_m
-\sum_{A,n}\frac{\hbar^2}{2M_A}
\left(2d^A_{mn}\cdot\nabla_A\chi_n+\tau^A_{mn}\chi_n\right),
$$
where the electronic inner products are
$$
d^A_{mn}=\langle\phi_m,\nabla_A\phi_n\rangle_r,\qquad
\tau^A_{mn}=\langle\phi_m,\nabla_A^2\phi_n\rangle_r.
$$
These terms arise simply because $T_N$ differentiates the electronic basis as well as the nuclear amplitudes. The elementary BO equation keeps only $T_N+E_m$; refined single-surface equations retain diagonal corrections.

For distinct, nondegenerate levels, differentiating the electronic eigenproblem gives
$$
d^A_{mn}=
\frac{\langle\phi_m,(\nabla_A H_e)\phi_n\rangle_r}{E_n-E_m},
\qquad m\ne n.
$$
Thus the electronic eigenvectors can rotate rapidly with $R$ even when $H_e(R)$ itself is smooth. Along a semiclassical nuclear trajectory $R(t)$, the induced off-diagonal coupling has energy scale $\hbar|\langle\phi_m,\dot\phi_n\rangle_r|$. Comparing it with the gap gives the useful local diagnostic
$$
\eta_{mn}(t)=
\frac{\hbar|\langle\phi_m,\dot H_e\phi_n\rangle_r|}
{|E_n-E_m|^2}.
$$
Small $\eta_{mn}$ for all relevant states along the path favors adiabatic following. This is a diagnostic, not a transition probability: the outcome depends on the evolution through the whole coupling region. In particular, a small gap alone does not imply transfer. The wavepacket must sample the region, and symmetry or the direction of motion can make the numerator vanish.

## Avoided crossings and conical intersections

An avoided crossing makes the competition quantitative. Suppose two states have uncoupled energies whose difference is $\alpha t$ along a nuclear trajectory, and a constant coupling $V$:
$$
H_e(t)=
\begin{pmatrix}
\alpha t/2 & V\\
V^* & -\alpha t/2
\end{pmatrix}.
$$
The minimum adiabatic gap is $2|V|$. For a complete passage starting on one adiabatic branch, the Landau–Zener probability of ending on the other is
$$
P_{\mathrm{switch}}=
\exp\!\left(-\frac{2\pi |V|^2}{\hbar|\alpha|}\right).
$$
A slow passage follows one adiabatic surface; a fast passage through the *same geometry* can switch surfaces with high probability.

At a conical intersection the gap actually closes. In two suitably scaled nuclear displacement coordinates $x,y$, the local two-state model is
$$
H_e-E_0 I=
\begin{pmatrix}x&y\\y&-x\end{pmatrix},
\qquad E_\pm=E_0\pm\sqrt{x^2+y^2}.
$$
The eigenvectors depend on half the polar angle, so their angular variation gives a derivative coupling of magnitude $1/(2\sqrt{x^2+y^2})$. It is the **single-state basis**, not the physical Hamiltonian, that becomes singular at the intersection. Moreover, a real eigenvector changes sign on a loop around the origin. Even if the nuclei avoid the degeneracy and remain adiabatic, that sign (a Berry phase of $\pi$) matters if nuclear paths interfere. In that case one can keep one surface but must include the geometric phase; for appreciable population transfer one must keep multiple states.

## Examples and what replaces a single surface

| System and process | Why one surface is inadequate | What is done instead |
|---|---|---|
| **Sodium iodide (NaI), photodissociation** | As the excited molecule stretches, states of ionic and covalent character form an avoided crossing. Part of the wavepacket can escape toward neutral Na and I while part remains temporarily trapped. | Propagate nuclear wavepackets on two coupled surfaces. A *diabatic* basis, chosen to preserve ionic and covalent character, represents the coupling as an off-diagonal potential rather than a large derivative. |
| **Ethylene, relaxation after ultraviolet excitation** | Twisting the C=C bond and pyramidalizing a carbon brings the excited and ground singlet states to a conical-intersection region. Transfer there converts electronic excitation into nuclear motion without photon emission (*internal conversion*). | Compute the intersecting states together and use coupled wavepacket dynamics or an ensemble of nuclear trajectories allowed to switch electronic surfaces (*surface hopping*). |
| **Nitric oxide scattering from gold, NO/Au(111)** | Vibrationally excited NO can lose vibrational energy to electron–hole excitations in the metal. A trajectory on the electronic ground-state surface has no such energy-loss channel, even though it can transfer energy to lattice vibrations. | Include electronic excitations explicitly, for example with charge-transfer models; in regimes of many weak excitations, approximate their net effect by electronic friction. |
| **Doped graphene, the Raman G phonon** | The zone-center optical vibration perturbs low-energy electronic states on a finite time scale. Their response at the phonon frequency can differ markedly from the static response assumed in a frozen-nuclei force-constant calculation. | Evaluate the frequency-dependent electron–phonon self-energy; its real and imaginary parts give a frequency shift and an electronic contribution to the linewidth. |

Finally, **quantum nuclear motion is not itself BO breakdown**. Tunneling, zero-point motion, and isotope effects can all occur in the nuclear Schrödinger equation on a single electronic surface. The BO question is whether that surface, with any required diagonal and geometric corrections, supplies an adequate electronic description of the nuclear dynamics.
