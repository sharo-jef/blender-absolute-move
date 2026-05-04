import bpy
import bmesh
from mathutils import Vector

class SimpleAbsoluteMove(bpy.types.Operator):
    """絶対座標を指定して移動"""
    bl_idname = "view3d.simple_absolute_move"
    bl_label = "絶対座標移動 (Absolute)"
    bl_options = {'REGISTER', 'UNDO'}

    # ユーザーが入力するXYZプロパティ
    loc: bpy.props.FloatVectorProperty(name="XYZ", subtype='TRANSLATION')

    @classmethod
    def poll(cls, context):
        return context.active_object is not None

    def invoke(self, context, event):
        obj = context.active_object
        
        # 実行前に、現在の「絶対座標」を計算してプロパティの初期値にセットする
        if obj.mode == 'EDIT':
            bm = bmesh.from_edit_mesh(obj.data)
            selected_verts = [v for v in bm.verts if v.select]
            if selected_verts:
                median_local = sum([v.co for v in selected_verts], Vector()) / len(selected_verts)
                self.loc = obj.matrix_world @ median_local
            else:
                self.loc = obj.matrix_world @ obj.location
        else:
            self.loc = obj.location

        # ダイアログを出さず、即座に execute へ移行させる
        return self.execute(context)

    def execute(self, context):
        obj = context.active_object
        
        if obj.mode == 'EDIT':
            bm = bmesh.from_edit_mesh(obj.data)
            selected_verts = [v for v in bm.verts if v.select]
            
            if not selected_verts:
                return {'CANCELLED'}

            median_local = sum([v.co for v in selected_verts], Vector()) / len(selected_verts)
            median_global = obj.matrix_world @ median_local
            
            offset_global = Vector(self.loc) - median_global

            for v in selected_verts:
                v_global = obj.matrix_world @ v.co
                v_global += offset_global
                v.co = obj.matrix_world.inverted() @ v_global

            bmesh.update_edit_mesh(obj.data)
            
        else:
            for o in context.selected_objects:
                o.location = self.loc

        return {'FINISHED'}

# 右クリックメニューに追加する関数
def menu_func(self, context):
    self.layout.separator()
    # メニューからの呼び出しでも強制的に invoke を経由させる（ここを追加）
    self.layout.operator_context = 'INVOKE_DEFAULT'
    self.layout.operator(SimpleAbsoluteMove.bl_idname, icon='OBJECT_ORIGIN')

def register():
    bpy.utils.register_class(SimpleAbsoluteMove)
    bpy.types.VIEW3D_MT_object_context_menu.append(menu_func)
    bpy.types.VIEW3D_MT_edit_mesh_context_menu.append(menu_func)

def unregister():
    bpy.utils.unregister_class(SimpleAbsoluteMove)
    bpy.types.VIEW3D_MT_object_context_menu.remove(menu_func)
    bpy.types.VIEW3D_MT_edit_mesh_context_menu.remove(menu_func)

if __name__ == "__main__":
    register()
