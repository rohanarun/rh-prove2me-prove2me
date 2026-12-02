import Lean

/-!
# Lean Environment DAG Extractor

Walks an imported `Lean.Environment` to emit module import edges, constant metadata,
and typed (`type` vs. `value`) constant dependencies for compact proof comparison.
-/

namespace RhProve2Me

open Lean

structure DeclNode where
  name : Name
  kind : String
  typeConstants : Array Name
  valueConstants : Array Name
  deriving ToJson

structure ProofDagExport where
  moduleCount : Nat
  directImports : Array Name
  declarations : Array DeclNode
  deriving ToJson

def collectConstantsFromExpr (e : Expr) : Array Name :=
  let (_, st) := e.getUsedConstants.foldl
    (fun (seen, acc) c =>
      if seen.contains c then (seen, acc)
      else (seen.insert c, acc.push c))
    ((∅ : NameSet), (#[] : Array Name))
  st

def classifyConstant (ci : ConstantInfo) : String :=
  match ci with
  | .thmInfo _ => "theorem"
  | .defnInfo _ => "definition"
  | .axiomInfo _ => "axiom"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quot"
  | .inductInfo _ => "inductive"
  | .ctorInfo _ => "constructor"
  | .recInfo _ => "recursor"

def extractFromEnv (env : Environment) : ProofDagExport :=
  let directImports := env.header.imports.map (·.module)
  let decls := env.constants.map₁.foldl (init := (#[] : Array DeclNode)) fun acc name ci =>
    let typeConsts := collectConstantsFromExpr ci.type
    let valueConsts := match ci.value? with
      | some v => collectConstantsFromExpr v
      | none => #[]
    acc.push {
      name := name
      kind := classifyConstant ci
      typeConstants := typeConsts
      valueConstants := valueConsts
    }
  {
    moduleCount := env.header.moduleNames.size
    directImports := directImports
    declarations := decls
  }

def dumpDagJson (modules : Array Name) : IO String := do
  initSearchPath (← findSysroot)
  let imports := modules.map (fun m => ({ module := m } : Import))
  let env ← importModules imports {}
  let exported := extractFromEnv env
  return (toJson exported).compress

def parseModuleNames (args : List String) : Array Name :=
  args.toArray.map (fun s => s.splitOn "." |>.foldl Name.str Name.anonymous)

unsafe def runCli (args : List String) : IO Unit := do
  let mods := parseModuleNames args
  let jsonStr ← dumpDagJson mods
  IO.println jsonStr

end RhProve2Me

unsafe def main (args : List String) : IO Unit :=
  RhProve2Me.runCli args
