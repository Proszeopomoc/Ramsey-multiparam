import RamseyCore.ProfileGraph42
import RamseyCore.Core37Scattered
import RamseyCore.Core37Consecutive

namespace RamseyCore.ProfileCertificate
open CoreCover43

private theorem outside (A V : List Nat) (hv : V.Nodup) :
    ∃ W : List Nat, W.Nodup ∧ (∀ x ∈ W, x ∈ V ∧ x ∉ A) ∧ V.length ≤ W.length + A.length := by
  induction A generalizing V with
  | nil => exact ⟨V,hv,fun x hx => ⟨hx,by simp⟩,by simp⟩
  | cons a A ih =>
    obtain ⟨W,hw,sub,sz⟩ := ih (V.erase a) (List.Nodup.sublist List.erase_sublist hv)
    refine ⟨W,hw,?_,?_⟩
    · intro x hx
      obtain ⟨hs,ha⟩ := sub x hx
      obtain ⟨ne,mem⟩ := hv.mem_erase_iff.mp hs
      exact ⟨mem, by simp [ne,ha]⟩
    · have h := List.le_length_erase (a := a) (l := V)
      simp only [List.length_cons]; omega

private theorem nodup_image (f : Nat → Nat) (S : List Nat) (hs : S.Nodup)
    (inj : ∀ i ∈ S, ∀ j ∈ S, f i = f j → i=j) : (S.map f).Nodup := by
  induction S with
  | nil => simp
  | cons a S ih =>
    simp only [List.map_cons, List.nodup_cons] at *
    refine ⟨?_,ih hs.2 (fun i hi j hj => inj i (by simp [hi]) j (by simp [hj]))⟩
    intro hm
    obtain ⟨j,hj,e⟩ := List.mem_map.mp hm
    exact hs.1 ((inj j (by simp [hj]) a (by simp) e) ▸ hj)

private theorem transport (c : Colour) (V : List Nat) (f : Nat → Nat)
    (sub : ∀ i, i<42 → f i ∈ V) (inj : ∀ i j, i<42 → j<42 → f i = f j → i=j)
    (hm : Mono5 (fun i j => c (f i) (f j)) (List.range 42)) : Mono5 c V := by
  rcases hm with ⟨S,hs,sz,nd,col⟩ | ⟨S,hs,sz,nd,col⟩
  · left
    refine ⟨S.map f,?_,by simpa using sz,nodup_image f S nd ?_,?_⟩
    · intro x hx
      obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hx
      exact sub i (List.mem_range.mp (hs i hi))
    · intro i hi j hj
      exact inj i j (List.mem_range.mp (hs i hi)) (List.mem_range.mp (hs j hj))
    · intro x hx y hy ne
      obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hx
      obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hy
      exact col i hi j hj (fun h => ne (congrArg f h))
  · right
    refine ⟨S.map f,?_,by simpa using sz,nodup_image f S nd ?_,?_⟩
    · intro x hx
      obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hx
      exact sub i (List.mem_range.mp (hs i hi))
    · intro i hi j hj
      exact inj i j (List.mem_range.mp (hs i hi)) (List.mem_range.mp (hs j hj))
    · intro x hx y hy ne
      obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hx
      obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hy
      exact col i hi j hj (fun h => ne (congrArg f h))

theorem blocked_of_profiles (g : Old) (block : ¬ FiveFit g) : Blocked g := by
  intro c hc V hv sz ho
  obtain ⟨a,mem,ainj,edges⟩ := ho
  obtain ⟨W,hw,wsub,wlen⟩ := outside (List.ofFn a) V hv
  simp only [List.length_ofFn] at wlen
  let f (i : Nat) := if h : i<37 then a ⟨i,h⟩ else W[i-37]!
  have last (i : Nat) (hi : i<42) : i-37 < W.length := by omega
  have tail (i : Nat) (hi : i<42) : W[i-37]! ∈ W := by
    rw [getElem!_pos W (i-37) (last i hi)]
    exact List.getElem_mem ..
  have disj (i : I37) (j : Nat) (hj : j<42) : a i ≠ W[j-37]! := by
    intro eq
    exact (wsub _ (tail j hj)).2 (List.mem_ofFn.mpr ⟨i,eq⟩)
  apply transport c V f
  · intro i hi
    unfold f
    split <;> first | exact mem _ | exact (wsub _ (tail i hi)).1
  · intro i j hi hj eq
    unfold f at eq
    split at eq <;> split at eq
    · exact congrArg Fin.val (ainj _ _ eq)
    · exact False.elim (disj _ j hj eq)
    · exact False.elim (disj _ i hi eq.symm)
    · rw [getElem!_pos W (i-37) (last i hi),getElem!_pos W (j-37) (last j hj)] at eq
      have := hw.getElem_inj.mp eq
      omega
  · apply labelled_block g block _ (fun i j => hc _ _)
    intro i j lt
    simpa [f,i.isLt,j.isLt] using (edges i j (Fin.ne_of_lt lt)).symm

theorem scattered_blocked : Blocked Core37Scattered.graph :=
  blocked_of_profiles _ Core37Scattered.no_five

theorem consecutive_blocked : Blocked Core37Consecutive.graph :=
  blocked_of_profiles _ Core37Consecutive.no_five

private theorem unflip_mono (c : Colour) (V : List Nat)
    (h : Mono5 (fun i j => !c i j) V) : Mono5 c V := by
  rcases h with ⟨S,sub,n,nd,cl⟩ | ⟨S,sub,n,nd,cl⟩
  · right
    exact ⟨S,sub,n,nd,fun x hx y hy ne => by simpa using cl x hx y hy ne⟩
  · left
    exact ⟨S,sub,n,nd,fun x hx y hy ne => by simpa using cl x hx y hy ne⟩

theorem flip_blocked (g : Old) (h : Blocked g) : Blocked (fun i j => !g i j) := by
  intro c hc V hv sz ho
  obtain ⟨f,mem,inj,edge⟩ := ho
  apply unflip_mono
  apply h (fun i j => !c i j) (fun i j => congrArg Bool.not (hc i j)) V hv sz
  refine ⟨f,mem,inj,?_⟩
  intro i j ne
  simpa using congrArg Bool.not (edge i j ne)

def verifiedFamily (p : Pattern) : Prop :=
  p = Core37Scattered.graph ∨ p = Core37Consecutive.graph ∨
  p = (fun i j => !Core37Scattered.graph i j) ∨ p = (fun i j => !Core37Consecutive.graph i j)

theorem upper_if_verified_family_covers (cover : Covers verifiedFamily) : Ramsey 5 5 43 := by
  apply upper_of_cover verifiedFamily cover
  intro p h
  rcases h with rfl | rfl | rfl | rfl
  · exact scattered_blocked
  · exact consecutive_blocked
  · exact flip_blocked _ scattered_blocked
  · exact flip_blocked _ consecutive_blocked

end RamseyCore.ProfileCertificate
